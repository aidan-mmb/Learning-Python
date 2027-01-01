# Day 21 Exercises

class Statistics:
    def __init__(self, lst = [0]):
        self.lst = lst
        import statistics as stat
        self.count = len(self.lst)
        self.sum = sum(self.lst)
        self.min = min(self.lst)
        self.max = max(self.lst)
        self.range = self.max - self.min
        self.mean = round(stat.mean(self.lst))
        self.median = stat.median(self.lst)
        self.mode = (stat.mode(self.lst), self.lst.count(stat.mode(self.lst)))
        self.std = round(stat.pstdev(self.lst), 1)
        self.var = round(stat.pvariance(self.lst), 1)
        def fd(lst, c):
            count = {}
            for i in lst:
                count[i] = count.get(i, 0) + 1
            ordered = []
            for n, p in count.items():
                ordered.append((p*100/self.count, n))
            ordered.sort(reverse=True)
            return ordered
        self.freq_dist = fd(self.lst, self.count)

    def describe(self):
        return f'''Count: {self.count}
Sum: {self.sum}
Min: {self.min}
Max: {self.max}
Range: {self.range}
Mean: {self.mean}
Median: {self.median}
Mode: {self.mode}
Variance: {self.var}
Standard Deviation: {self.std}
Frequency Distribution: {self.freq_dist}'''

ages = [31, 26, 34, 37, 27, 26, 32, 32, 26, 27, 27, 24, 32, 33, 27, 25, 26, 38, 37, 31, 34, 24, 33, 29, 26]
data = Statistics(ages)
print(data.describe())

class PersonAccount:
    def __init__(self, firstname="", lastname="", incomes=[], expenses=[]):
        self.firstname = firstname
        self.lastname = lastname
        self.incomes = incomes
        self.expenses = expenses

    def total_income(self):
        total = 0
        for i, txt in self.incomes:
            total += i
        return total

    def total_expenses(self):
        total = 0
        for i, txt in self.expenses:
            total += i
        return total

    def account_info(self):
        print(f'First Name: {self.firstname}')
        print(f'Last Name: {self.lastname}')
        print(f'Incomes: {self.incomes}')
        print(f'Expenses: {self.expenses}')

    def add_income(self, amount, description):
        self.incomes.append((amount, description))

    def add_expense(self, amount, description):
        self.expenses.append((amount, description))

    def account_balance(self):
        print('Account Balance:', self.total_income() - self.total_expenses())