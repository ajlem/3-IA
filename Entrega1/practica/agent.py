import random
import time
from queue import PriorityQueue

from base.entorn import Accio
from practica import joc
from practica.joc import Accions
#from practica.Estado import Estado

DEEP_DEBUG = True # accion que se está ejecutando y poco más

PRIMER_AGENT = True

'''
    USAR_ALGORITMO:
    1 = DFS (depth first search)
    2 = A*
    3 = Minimax con poda alfa-beta
'''
USAR_ALGORITMO = 2

class State: # Prueba añadiendo un nodo padre
    def __init__(self, agent, perception,  parent=None, action=None, orientacio=None, costo=0):
        self.agent = agent
        self.perception = perception
        self.position = perception['AGENTS'][agent]
        self.goal = perception['DESTI']
        self.walls = perception['PARETS']
        self.grid_size = len(perception['TAULELL']), len(perception['TAULELL'][0])

        self.parent = parent
        self.action = action
        self.orientacio = orientacio
        self.cost = costo  # Costo acumulado g(n)

    def calculate_heuristics(self):
        # Heurística para A*: Manhattan
        x1, y1 = self.position
        x2, y2 = self.goal
        return abs(x1 - x2) + abs(y1 - y2)

    def calculate_f(self): #calculo de costes A*, sumatorio de coste acumulado y heuristica
        return self.cost + self.calculate_heuristics()

    def is_goal(self):
        return self.position == self.goal

    def generate_children(self):
        children = []

        moves = [(0, -1, Accions.MOURE,"N"), (0, 1, Accions.MOURE,"S"), (1, 0, Accions.MOURE,"E"), (-1, 0, Accions.MOURE,"O"),
                 (0, -2, Accions.BOTAR,"N"), (0, 2, Accions.BOTAR,"S"), (2, 0, Accions.BOTAR,"E"), (-2, 0, Accions.BOTAR,"O"),
                 (0, 0, Accions.POSAR_PARET, "N"), (0, 0, Accions.POSAR_PARET, "S"), (0, 0, Accions.POSAR_PARET, "E"), (0, 0, Accions.POSAR_PARET, "O") # PARA MINIMAX
        ]

        for dx, dy, action, orienta in moves:
            new_x, new_y = self.position[0] + dx, self.position[1] + dy
            if 0 <= new_x < self.grid_size[0] and 0 <= new_y < self.grid_size[1] and (new_x, new_y) not in self.walls:
                new_cost = self.cost + (1 if action is Accions.MOURE else 2 if action is Accions.BOTAR else 4 if action is Accions.POSAR_PARET else 0) #prueba costes
                if action is Accions.POSAR_PARET:
                    loc_X, loc_Y = new_x, new_y
                    if orienta=="N":
                        loc_Y=loc_Y-1
                    if orienta=="S":
                        loc_Y=loc_Y+1
                    if orienta=="E":
                        loc_X=loc_X+1
                    if orienta == "O":
                        loc_X = loc_X - 1
                    if 0 <= loc_X < self.grid_size[0] and 0 <= loc_Y < self.grid_size[1] and (loc_X, loc_Y) not in self.goal and (loc_X, loc_Y) not in self.walls:
                        self.walls.add((loc_X, loc_Y))
                    else:
                        break
                children.append((State(self.agent, {
                    'AGENTS': {self.agent: (new_x, new_y)},
                    'DESTI': self.goal,
                    'PARETS': self.walls,
                    'TAULELL': self.perception['TAULELL']
                }, self, action,orienta,new_cost), action)) #PRUEBA!!!!

        #print(children)
        return children

    def __hash__(self):
        return hash((self.position, tuple(self.walls)))

    def __eq__(self, other):
        return self.position == other.position and self.walls == other.walls

    def __lt__(self, other): #prueba para A*
        return self.cost < other.cost

    def evaluate_state(self, maximizing_agent): #TEST MINIMAX
        # Usando distancia de Manhattan
        manhattan_distance = self.calculate_heuristics()
        if self.agent == maximizing_agent:
            return -manhattan_distance  # Menos distancia mejor para (ALFA - MAX)
        else:
            return manhattan_distance  # Mayor distancia mejor para (BETA - MIN)

class Viatger(joc.Viatger):
    first_time=True

    def __init__(self, *args, **kwargs):
        super(Viatger, self).__init__(*args, **kwargs)

        self.soyMax = False
        print("SOY AGENTE")
        print(self.nom)
        print(Viatger.first_time)
        if Viatger.first_time:
            self.soyMax=True
        Viatger.first_time = False
        self.__proves = [
            (Accions.MOURE, "E"),
            (Accions.MOURE, "S"),
            (Accions.MOURE, "N"),
            (Accions.MOURE, "O"),
            (Accions.BOTAR, "S"),
            (Accions.BOTAR, "N"),
            (Accions.BOTAR, "E"),
            (Accions.BOTAR, "O"),
            (Accions.POSAR_PARET, "S"),
            (Accions.POSAR_PARET, "N"),
            (Accions.POSAR_PARET, "E"),
            (Accions.POSAR_PARET, "O"),

        ]
        #self.__toVisit = None
        #self.__visited = None
        #self.__pathsMeta = None

        #TEST
        self.__action_stack = []
        self.__search_done = False
        self.__first_call = True

        #TEST MINIMAX
        self.__visitatsMM = None
        self.initTime = 0
        self.timeElapsed = 0
        self.visited_states = set()  # Historial d'estats visitats

    def pinta(self, display):
        pass


    def actua(self, percepcio: dict) -> Accions | tuple[Accions, str]:
        if self.__first_call:
            # Ejecutaremos el algoritmo correspondiente la **primera** vez que se llama a actua()
            self.__first_call = False

            self.initTime = time.time() #Iniciar temporizador

            if USAR_ALGORITMO==1:
                print("USANDO DFS")
                self.search_Depth(State(self.nom, percepcio)) # BÚSQUEDA CON DEPTH-FIRST SEARCH (DFS)
            elif USAR_ALGORITMO==2:
                print("USANDO A*")
                self.a_star_search(State(self.nom, percepcio)) #BÚSQUEDA CON A*
            elif USAR_ALGORITMO==3:
                #if self.soyMax:
                print("USANDO MINIMAX")
                self.__visitatsMM = dict()
                basura_, goal_state = self.minimax_search(State(self.nom, percepcio), depth=20, max_player=self.soyMax)
                if goal_state:
                    print("GOAL REACHED!")
                    actions_final = self.trace_back_actions(goal_state)
                    print(actions_final)
                    self.__action_stack = actions_final
                    print("COST:")
                    print(goal_state.cost)
                    self.__action_stack = actions_final
                    self.__search_done = True
            else:
                print("USAR_ALGORITMO TIENE UN VALOR NO APROPIADO. VALORES POSIBLES: 1,2,3")
        if self.__action_stack and self.__search_done:
            next_action = self.__action_stack.pop(0)
            if DEEP_DEBUG:
                print(f"Executing: {next_action}")
            return next_action
        else:
            return Accions.ESPERAR

    def search_Depth(self, initial_state):
        stack = [initial_state]
        stack_actions = []
        visited = set()

        while stack:
            state = stack.pop(-1)
            #print(state)
            if state.is_goal():
                print("GOAL!!!")
                self.timeElapsed = time.time() - self.initTime
                print("--- %s seconds ---" % self.timeElapsed)
                #print(stack)
                #print("GOAL STATE")
                #print(state)
                #print("VISITED NODES")
                #print(visited)
                #print("STACKED ACTIONS")
                #print(stack_actions)

                print("ACCIONES A REALIZAR - DFS: ")
                actions_final = self.trace_back_actions(state)
                print(actions_final)
                self.__action_stack = actions_final
                self.__search_done = True
                print("COST:")
                print(state.cost)
                return Accions.ESPERAR

            visited.add(state)
            for child,action in state.generate_children():
                if child not in visited:
                    stack.append(child)
                    stack_actions.append(action)

        return Accions.ESPERAR

    def trace_back_actions(self,goal_state):
        actions = []
        current_state = goal_state
        while current_state.parent is not None:
            actions.append((current_state.action,current_state.orientacio))  # Añadir acción
            current_state = current_state.parent  # Mover al nodo padre
        actions.reverse()  # Como hemos ido de hoja a raíz, girar
        return actions

    def a_star_search(self, initial_state):
        open_set = PriorityQueue() #Uso de una cola de prioridad
        open_set.put((initial_state.calculate_f(), initial_state))
        visited = set()

        while not open_set.empty():
            _, current_state = open_set.get()

            if current_state.is_goal():
                print("GOAL!!!")
                self.timeElapsed = time.time() - self.initTime
                print("--- %s seconds ---" % self.timeElapsed)
                actions_final = self.trace_back_actions(current_state)
                print("ACCIONES A REALIZAR - A*: ")
                print(actions_final)
                self.__action_stack = actions_final
                self.__search_done = True
                print("COST:")
                print(current_state.cost)
                return Accions.ESPERAR

            visited.add(current_state)

            for child, action in current_state.generate_children():
                if child not in visited:
                    open_set.put((child.calculate_f(), child))

    def minimax_search(self, state, depth, alpha=float('-inf'), beta=float('inf'), max_player=True):
        if depth == 0 or state.is_goal(): #or state in self.visited_states:   ##PRUEBA
            #if depth==0:
                #print("ended because depth==0")
            return state.evaluate_state(max_player), state

        #self.visited_states.add(state)  # Marca l'estat com a visitat

        if max_player:
            max_eval = float('-inf')
            #best_action = None
            best_state = None
            for child, action in state.generate_children():
                eval_score, potential_state = self.minimax_search(child, depth - 1, alpha, beta, False)
                if eval_score > max_eval:
                    max_eval = eval_score
                    #best_action = action
                    best_state = potential_state
                alpha = max(alpha, eval_score)
                if beta <= alpha:
                    break
            return max_eval, best_state
        else:
            min_eval = float('inf')
            #best_action = None
            best_state = None
            for child, action in state.generate_children():
                eval_score, potential_state = self.minimax_search(child, depth - 1, alpha, beta, True)
                if eval_score < min_eval:
                    min_eval = eval_score
                    #best_action = action
                    best_state = potential_state
                beta = min(beta, eval_score)
                if beta <= alpha:
                    break
            return min_eval, best_state