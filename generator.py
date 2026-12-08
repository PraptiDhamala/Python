def my_generator():
    for i in range(50):
        yield i


gen1=my_generator()

for j in gen1:
    print(j)