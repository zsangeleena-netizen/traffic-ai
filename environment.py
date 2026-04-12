class TrafficEnv:
    def __init__(self, level):
        self.level = level

    def reset(self):
        return [0.6, 0.4]

    def step(self, action):
        if self.level == "easy":
            reward = 0.8
        elif self.level == "medium":
            reward = 0.6
        else:
            reward = 0.4

        done = True
        return [0.6, 0.4], reward, done
