class BatchDataIterator:
    def __init__(self, data, batch_size=3):
        self.data = data
        self.batch_size = batch_size
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.data):
            raise StopIteration

        start = self.index
        end = min(self.index + self.batch_size, len(self.data))
        self.index = end
        return self.data[start:end]


# Example data
records = ["Rec1", "Rec2", "Rec3", "Rec4", "Rec5", "Rec6", "Rec7"]
processor = BatchDataIterator(records, batch_size=3)

for batch in processor:
    print(batch)
