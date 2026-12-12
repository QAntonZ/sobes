class Stack:
    def __init__(self):
        self.body = []

    def is_empty(self) -> bool:
        if len(self.body) == 0:
            return True
        else:
            return False

    def push(self, item):
        self.body = [item] + self.body
        return

    def pop(self):
        return self.body.pop(0)

    def peek(self):
        return self.body[0]

    def size(self):
        return len(self.body)

def zadacha(spis):
    st = Stack()
    skobki = {")" : "(", "]" : "[", '}' : "{"}
    for item in spis:
        if item in skobki.values():
            st.push(item)
        elif item in skobki:
            if len(st.body) == 0 or skobki[item] != st.peek():
                return  ("Несбалансированно")
            else:
                st.pop()
    if st.is_empty() == True:
        return ("Сбалансированно")
    else:
        return  ("Несбалансированно")

if __name__ == '__main__':
    user_input = input("Введите строку со скобками: ")
    print(zadacha(user_input))