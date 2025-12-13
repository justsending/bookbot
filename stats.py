def num_words(text):
	count = text.split()
	num_words = len(count)
	#print(f"Found {num_words} total words")
	return num_words

def num_chars(text):
	chars = list(text)
	dict = {'a': 0, 'b': 0, 'c': 0, 'd': 0, 'e': 0, 'f': 0, 'g': 0, 'h': 0, 'i': 0, 'j': 0, 'k': 0, 'l': 0, 'm': 0, 'n': 0, 'o': 0, 'p': 0, 'q': 0, 'r': 0, 's': 0, 't': 0, 'u': 0, 'v': 0, 'w': 0, 'x': 0, 'y': 0, 'z': 0}
	for c in chars:
		for k in dict.keys():
			if k in c.lower():
				dict[k] += 1
	#print(dict)
	return dict

def sorted_list(text):
	words = num_words(text)
	chars = num_chars(text)
	tempList = []

	for c in chars:
		tempDict = {}
		tempDict["char"] = c
		tempDict["num"] = chars[c]
		tempList.append(tempDict)
	#print(tempList)

	tempList.sort(reverse=True, key=sorter)

	for d in tempList:
		print(f"{d['char']}: {d['num']}")
	print(f"Found {words} total words")

def sorter(list):
	return list["num"]
