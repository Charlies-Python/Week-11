def countdown(count):
    if count == 0:
        print("Lift off.")
    else:
        print(count)
        countdown(count-1)
countdown(10)
def left_string(in_str):
    print(in_str[0])
    if len(in_str)>1:
        left_string(in_str[1:])
left_string("make me tall and long")
def multiples(multiples_of, start_at):
    x = multiples_of * start_at
    if x<1000:
        print(x)
        multiples(multiples_of, start_at+1)
multiples(69,2)
