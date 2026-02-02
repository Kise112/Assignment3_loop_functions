text = input("Enter a string: ")

length = len(text)
mid = length // 2

if length % 2 == 0:
    print("Middle characters:", text[mid - 1: mid + 1])
else:
    print("Middle character:", text[mid])