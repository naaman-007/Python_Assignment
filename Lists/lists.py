# # # # # # # 1
# # # # # # arr = [12, 7, 19, 4, 25]
# # # # # # print("First:", arr[0])
# # # # # # print("Last:", arr[-1])

# # # # # # 2
# # # # # colors = ["red", "blue", "green", "yellow"]
# # # # # print(colors[2])

# # # # # 3
# # # # foods = ["bread", "rice", "pasta", "soup", "salad"]
# # # # print(foods[-2])

# # # # 4
# # # scores = [60, 75, 80, 90]
# # # scores[1] = 85
# # # print(scores)

# # # 5
# # arr = [3, 6, 9, 12, 15, 18]
# # print(arr[:3])

# # 6
# letters = ["a", "b", "c", "d", "e"]
# print(letters[2:])

# # 7
# arr = [2, 4, 6, 8, 10, 12, 14]
# print(arr[::2])

# # 8
# letters = ["p", "y", "t", "h", "o"]
# print(letters[::-1])

# # 9
# arr = [5, 10, 15]
# arr.append(20)
# print(arr)

# # 10
# arr1 = [1, 2, 3]
# arr2 = [4, 5]
# arr1.extend(arr2)
# print(arr1)

# # 11
# arr = [4, 2, 4, 7, 4, 9]
# print(arr.count(4))

# # 12
# arr = [8, 3, 10, 1, 6]
# arr.sort()
# print(arr)

# # 13
# matrix = [
#     [11, 12, 13],
#     [21, 22, 23]
# ]
# print(matrix[1][0])

# # 14
# matrix = [
#     [1, 2, 3],
#     [4, 5, 6]
# ]
# for row in matrix:
#     print(sum(row))

# 15
a = [
    [1, 2],
    [3, 4]
]
b = [
    [5, 6],
    [7, 8]
]
for i in range(2):
    for j in range(2):
        print(a[i][j] + b[i][j], end=" ")
    print()