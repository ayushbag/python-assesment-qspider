def schedule(tasks):
    result = []
    for key, task in tasks.items():

        # self dependency
        if key in task:
            return None

        for t in task:
            if t not in result:
                result.append(t)

        if key not in result:
            result.append(key)

    return result

# TEST ASSERTIONS >

# 1. Valid Output
tasks = {"T1": [], "T2": ["T1"], "T3": ["T1"], "T4": ["T2", "T3"]}

print(schedule(tasks=tasks))
# Output: ['T1', 'T2', 'T3', 'T4']


# 2. Self dependency
tasks1 = {"T1": [], "T2": ["T1", "T2"], "T3": ["T1"], "T4": ["T2", "T3"]}

print(schedule(tasks=tasks1))
# Output: None


# 3. Empty output
tasks2 = {}

print(schedule(tasks=tasks2))
# Output: []
