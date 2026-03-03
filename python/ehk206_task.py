def averageLength(myList):
    return sum(len(word) for word in myList)/len(myList)

hi = {"Hello", "Goodbye", "Wow", "aaaaaaaaaaaaaaaaaaaaaa"}

print(averageLength(hi))