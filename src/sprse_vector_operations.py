class SparseVector:
    def __init__(self,nums):
        self.pairs = []
        for position,value in enumerate(nums):
            if value != 0:
                self.pairs.append([position, value])

    def dot(self,other):
        result = 0
        p1, p2 = 0, 0

        while p1<len(self.pairs) and p2<len(other.pairs):
            indx_1, value_1 = self.pairs[p1]
            indx_2, value_2 = other.pairs[p2]

            if indx_1 == indx_2:
                if value_1 != 0 and value_2 != 0:
                    result += value_1 * value_2

                p1 += 1
                p2 += 1

            elif indx_1 > indx_2:
                p2 += 1

            else:
                p1 += 1

        return result

    def add(self,other):
        result_pairs = []
        p1, p2 = 0, 0
        while p1<len(self.pairs) and p2<len(other.pairs):
            indx_1, value_1 = self.pairs[p1]
            indx_2, value_2 = other.pairs[p2]

            if indx_1 == indx_2:
                total_value = value_1 + value_2
                if total_value != 0:
                    result_pairs.append([indx_1, total_value])

                p1 += 1
                p2 += 1

            elif indx_1 > indx_2:
                result_pairs.append(other.pairs[p2])
                p2 += 1
            
            else:
                result_pairs.append(self.pairs[p1])
                p1 += 1

        while p1<len(self.pairs):
            result_pairs.append(self.pairs[p1])
            p1 += 1

        while p2<len(other.pairs):
            result_pairs.append(other.pairs[p2])
            p2 += 1

        new_vec = SparseVector([])
        new_vec.pairs = result_pairs
        return new_vec


a = [1, 0, 0, 2, 3]
b = [0, 3, 0, 4, 0]
v1 = SparseVector(a)
v2 = SparseVector(b)
result = v1.add(v2)
print(result.pairs)

dot_product = v1.dot(v2)
print(dot_product)

c = [0, 0, 0, 1, 0, 0, 2]  # longer than v1
v3 = SparseVector(c)
print(v1.add(v3).pairs)