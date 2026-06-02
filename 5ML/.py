def manhattan_distance(x1, x2):
    distance = 0
    for i in range(len(x1)):
        diff = x1[i] - x2[i]
        if diff < 0:
            diff = -diff 
        distance += diff
    return distance

def knn_predict(X_train, y_train, X_test, k=3):
    predictions = []
    for test_point in X_test:
        distances = []
        for i in range(len(X_train)):
            dist = manhattan_distance(test_point, X_train[i])
            distances.append([dist, y_train[i]])
        
        k_neighbors = []
        temp_distances = distances.copy()
        for _ in range(k):
            min_index = 0
            for j in range(1, len(temp_distances)):
                if temp_distances[j][0] < temp_distances[min_index][0]:
                    min_index = j
            k_neighbors.append(temp_distances[min_index])
            temp_distances.pop(min_index)

        print("Test point:", test_point)
        print("Manhattan distances and labels of k nearest neighbors:")
        for neighbor in k_neighbors:
            print("  Distance:", neighbor[0], ", Label:", neighbor[1])

        label_counts = []
        for neighbor in k_neighbors:
            label = neighbor[1]
            found = False
            for pair in label_counts:
                if pair[0] == label:
                    pair[1] += 1
                    found = True
                    break
            if not found:
                label_counts.append([label, 1])

        max_count = 0
        predicted_label = None
        for pair in label_counts:
            if pair[1] > max_count:
                max_count = pair[1]
                predicted_label = pair[0]

        print("Predicted class label:", predicted_label)
        print()
        predictions.append(predicted_label)
    return predictions

X_train = [
    [1, 2],
    [2, 3],
    [3, 1],
    [6, 5],
    [7, 7],
    [8, 6]
]

y_train = ['A', 'A', 'A', 'B', 'B', 'B']

X_test = [
    [2, 2],
    [7, 5]
]

k = 3
knn_predict(X_train, y_train, X_test, k)



