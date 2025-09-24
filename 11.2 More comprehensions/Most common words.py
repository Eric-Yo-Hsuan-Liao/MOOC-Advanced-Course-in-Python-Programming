import string

def most_common_words(filename: str, lower_limit: int):
    new_list = []
    with open(filename, 'r') as file:
        for line in file:
            words = [''.join(c for c in s if c not in string.punctuation) for s in line]
            words = ''.join(char for char in words)      
            words = words.replace('\n','')
            words = words.split()
            new_list.append(words)
    flatlist = [word for innerlist in new_list for word in innerlist]
    return {word: flatlist.count(word) for word in flatlist if flatlist.count(word) >= lower_limit}


answer = most_common_words("comprehensions.txt", 3)
print(answer)