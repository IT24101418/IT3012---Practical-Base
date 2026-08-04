# simulator.py
from grid_game import GridHuntGame
from agent import ModelBasedAgent
# from agent import ModelBasedAgent


def run_grid_hunt():

    env = GridHuntGame()

    # Simple Reflex Agent
    agent = ModelBasedAgent()

    # Model Based Agent test 
    # agent = ModelBasedAgent()

    print("=== Grid Hunt Started ===")

    while not env.is_done():

        percept = env.get_percept()

        action = agent.sense_and_act(percept)

        env.execute_action(agent, action)

        print("--------------------------------")
        print("Percept :", percept)
        print("Action  :", action)
        print("Score   :", env.score)
        print("--------------------------------")

    print("\nGame Finished")
    print("Final Score :", env.score)
    print("Steps :", env.steps)


if __name__ == "__main__":
    run_grid_hunt()