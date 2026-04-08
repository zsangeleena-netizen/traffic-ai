
from environment import TrafficEnv
import random

def run_task(level):
    env = TrafficEnv(level)
    state = env.reset()

    total_reward = 0
    steps = 0

    while True:
        ambulance = random.choice([True, False])
        accident = random.choice([True, False])

        if ambulance:
            print("🚑 Ambulance detected → clearing traffic")
            action = 0

        elif accident:
            print("🚨 Accident detected → notifying authorities")
            action = 1

        else:
            action = 0 if state[0] > state[1] else 1

        state, reward, done = env.step(action)

        total_reward += reward
        steps += 1

        if done or steps > 20:
            break

    return max(0, min(1, total_reward / 100))


print("start")

for level in ["easy", "medium", "hard"]:
    print("step:", level)
    score = run_task(level)
    print(level, ":", score)

print("end")
