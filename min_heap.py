class MinHeap:
    def __init__(self):
        self.heap=[]
    def is_empty(self):
        return  len(self.heap)==0
    def insert(self,priority,data):
        self.heap.append((priority,data))
        self._heapify_up(len(self.heap) - 1)
    def extract_min(self):
        if self.is_empty():
            return None
        if len(self.heap)==1:
            return self.heap.pop()
        minimum=self.heap[0]
        self.heap[0]=self.heap.pop()
        self._heapify_down(0)
        return minimum
    def _heapify_up(self,index):
        while index>0:
            parent_index=(index-1)//2
            if self.heap[index][0]>=self.heap[parent_index][0]:
                break
            self.heap[index],self.heap[parent_index]=(
                self.heap[parent_index],
                self.heap[index]
            )
            index=parent_index
    def _heapify_down(self,index):
        size=len(self.heap)
        while True:
            left_index=2*index + 1 
            right_index=2*index + 2
            smallest_index=index

            if(
                left_index < size and self.heap[left_index][0] < self.heap[smallest_index][0]
            ):
                smallest_index=left_index
            if(
                right_index < size and self.heap[right_index][0] < self.heap[smallest_index][0]
            ):
                smallest_index=right_index
            if smallest_index==index:
                break
            self.heap[index],self.heap[smallest_index]=( self.heap[smallest_index],self.heap[index])
            index=smallest_index
    def display(self):
        print(self.heap)

if __name__ == "__main__":
    heap=MinHeap()
    heap.insert(10,"A")
    heap.insert(5,"B")
    heap.insert(20,"C")
    heap.insert(2,"D")
    heap.insert(8,"E")
    print("Heap:")
    heap.display()
    print("\nExtracting elements in priority order:")
    while not heap.is_empty():
        priority,data=heap.extract_min()
        print(f"Priority:{priority},Data:{data}")
