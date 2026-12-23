'''def accept_issues():
    """Issues description"""
    descriptions = []
    for i in range(5):
        issue = input(f"Enter the issue {i+1}: ")
        descriptions.append(issue)
    return descriptions
#print(accept_issues())
#print(descriptions)
descriptions=(accept_issues())
def count_words(descriptions):
    """counut words"""
    stop_words = {'is','a','an','and','the','to'}
    freq = {'i': 2, 'am': 2, 'trying': 2, 'access': 1, 'login': 3, 'page': 2, 'not': 2, 'working': 1, 'when': 1, 'enter': 1, 'password': 2, 'limit': 1, 'reached': 1, 'username': 1, 'values': 1, 'are': 1, 'matched': 1, 'as': 1, 'exist': 1, 'it': 1, 'shows': 1, 'invalid': 1, 'credentials': 1}

    for description in descriptions:
        #ignore the cases upper or lower
        description = description.lower()
    #replace the punctuations with spaces
        for symbol in ".,!?,-":
            description = description.replace(symbol,"")
        words = description.split()
        for word in words:
            if word not in stop_words:
                freq[word]=freq.get(word,0)+1
    return freq
print(count_words(descriptions))'''
frequency = {'i': 2, 'am': 2, 'trying': 2, 'access': 1, 'login': 3, 'page': 2, 'not': 2, 'working': 1, 'when': 1, 'enter': 1, 'password': 2, 'limit': 1, 'reached': 1, 'username': 1, 'values': 1, 'are': 1, 'matched': 1, 'as': 1, 'exist': 1, 'it': 1, 'shows': 1, 'invalid': 1, 'credentials': 1}
def display_results(frequency):
    """Display the top 3 frequently occuring words"""
    sorted_words = sorted(frequency.items(),key=lambda x:(-x[1],x[0]))
    print("\n Top 3 frequently occuring words")
    for word,count in sorted_words[:3]:
        print(word,":",count)
    print("\n Total Unique meaningfuk words:",len(frequency))
print(display_results(frequency))
