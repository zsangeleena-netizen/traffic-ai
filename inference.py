import random

while True:
    ambulance = random.choice([True, False])
    accident = random.choice([True, False])

    if ambulance:
        print("🚑 Ambulance detected → clearing traffic")
        action = 0  # prioritize lane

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
