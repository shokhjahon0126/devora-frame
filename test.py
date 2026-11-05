from parse import parse

parse = parse("Hi my name is {name}","Hi my name is Shokhjahon")

print(parse.named.get('name'))