import random

class TrafficEnv:
    def __init__(self, level="easy"):
        self.level = level

    def reset(self):
        self.traffic_left = random.randint(1, 10)
        self.traffic_right = random.randint(1, 10)

        if self.level == "easy":
            self.priority_left = 0
            self.priority_right = 0
            self.accident = 0

        elif self.level == "medium":
            self.priority_left = random.randint(0, 1)
            self.priority_right = random.randint(0, 1)
            self.accident = 0

        else:
            self.priority_left = random.randint(0, 1)
            self.priority_right = random.randint(0, 1)
            self.accident = random.randint(0, 1)

        return self.state()

    def state(self):
        return (
            self.traffic_left,
            self.traffic_right,
            self.priority_left,
            self.priority_right,
            self.accident
        )

    def step(self, action):
        reward = 0

        if self.level == "hard" and self.accident == 1:
            reward += 5

        if action == 0:
            cleared = min(3, self.traffic_left)
            self.traffic_left -= cleared
            reward += cleared * 2

            if self.priority_left == 1:
                reward += 20
            if self.priority_right == 1:
                reward -= 20

        else:
            cleared = min(3, self.traffic_right)
            self.traffic_right -= cleared
            reward += cleared * 2

            if self.priority_right == 1:
                reward += 20
            if self.priority_left == 1:
                reward -= 20

        congestion = self.traffic_left + self.traffic_right
        reward -= congestion * 0.5

        done = (self.traffic_left == 0 and self.traffic_right == 0)

        return self.state(), reward, done
