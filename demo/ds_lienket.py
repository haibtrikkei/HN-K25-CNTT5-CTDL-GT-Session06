class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

    def _create_node(self, value, next=None):
        self.value = value
        self.next = next

    

    def _viewlist(self):
        while self != None:
            print(self.value)
            self = self.next

head = Node(10)
head._viewlist()
