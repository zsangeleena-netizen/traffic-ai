from environment import TrafficEnv

def run_task(level):
    env = TrafficEnv(level)
    state = env.reset()

    total_reward = 0
    steps = 0

    while True:
        action = 0 if state[0] > state[1] else 1

        state, reward, done = env.step(action)
        total_reward += reward
        steps += 1

        if done or steps > 20:
            break

    return max(0, min(1, total_reward / 100))


for level in ["easy", "medium", "hard"]:
    print(level, ":", run_task(level))
