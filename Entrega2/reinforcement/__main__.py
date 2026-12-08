import logging

#from reinforcement.agent import AgentQ
from reinforcement.agentSARSA import AgentSARSA
from reinforcement.joc import Laberint


def main():
    logging.basicConfig(
        format="%(levelname)-8s: %(asctime)s: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        level=logging.INFO,
    )  # Only show messages *equal to or above* this level

    game = Laberint()
    #agent = AgentQ(game)
    agent = AgentSARSA(game)
    h, w, _ = agent.train(
        discount=0.90,
        exploration_rate=0.10,
        learning_rate=0.6,
        episodes=1000, #con más episodios se debería conseguir la convergencia de ganar desde cualquier posición inicial más frecuentemente
        # podría darse el caso de que en 1000 episodios no llegue a converger y la posición de inicio que se asigne no se haya encontrado un camino ganador
        stop_at_convergence=True,
    )

    game.reset()

    #test_pos=(0,6)
    #test_pos = (2, 7)
    #game.reset(test_pos)

    game.set_agent([agent])
    game.comencar()


if __name__ == "__main__":
    main()
