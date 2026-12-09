
# ==========================================
# 1. Function
# ==========================================
# Introduction to new things
In the previous chapter we used several functions provided by Python, like int and
float, and a few provided by the math module, like sqrt and pow. In this chapter, you
will learn how to create your own functions and run them. And we’ll see how one
function can call another. As examples, we’ll display lyrics from Monty Python songs.
These silly examples demonstrate an important feature—the ability to write your own
functions is the foundation of programming.

This chapter also introduces a new statement, the for loop, which is used to repeat a
computation.

# ==========================================
# 2. Defining Function (p. 2)
# ==========================================
# Defining New Functions
A function definition specifies the name of a new function and the sequence of state‐
ments that run when the function is called. Here’s an example:
def print_lyrics():
 print("I'm a lumberjack, and I'm okay.")
 print("I sleep all night and I work all day.")

def is a keyword that indicates that this is a function definition. The name of the
function is print_lyrics. Anything that’s a legal variable name is also a legal func‐
tion name.

The empty parentheses after the name indicate that this function doesn’t take any
arguments.

The first line of the function definition is called the header—the rest is called the
body. The header has to end with a colon and the body has to be indented. By con‐
vention, indentation is always four spaces. The body of this function is two print statements; in general, the body of a function can contain any number of statements
of any kind.

Defining a function creates a function object, which we can display like this:
print_lyrics # <function __main__.print_lyrics()>

The output indicates that print_lyrics is a function that takes no arguments.
__main__ is the name of the module that contains print_lyrics.

Now that we’ve defined a function, we can call it the same way we call built-in
functions:
def print_lyrics():
 print("I'm a lumberjack, and I'm okay.")
 print("I sleep all night and I work all day.")
print_lyrics() # I'm a lumberjack, and I'm okay.
               # I sleep all night and I work all day.
(When the function runs, it executes the statements in the body, which display the first
two lines of “The Lumberjack Song.”)

# ==========================================
# 3. Parameters (p. 3)
# ==========================================
# Parameters
Some of the functions we have seen require arguments; for example, when you call
abs you pass a number as an argument. Some functions take more than one argu‐
ment; for example, math.pow takes two, the base and the exponent.

  Here is a definition for a function that takes an argument:
def print_twice(string):
 print(string)
 print(string)

  The variable name in parentheses is a parameter. When the function is called, the
value of the argument is assigned to the parameter. For example, we can call
print_twice like this:
def print_twice(string):
 print(string)
 print(string)
print_twice('Dennis Moore, ')
# Dennis Moore,
# Dennis Moore, 

Running this function has the same effect as assigning the argument to the parameter
and then executing the body of the function, like this:
string = 'Dennis Moore, '
print(string)
print(string)
# Dennis Moore,
# Dennis Moore, 

You can also use a variable as an argument:
def print_twice(string):
 print(string)
 print(string)
line = 'Dennis Moore, '
print_twice(line)
# Dennis Moore,
# Dennis Moore, 

In this example, the value of line gets assigned to the parameter string.

# ==========================================
# 4. Calling Function (p. 4)
# ==========================================
# Calling Function
Once you have defined a function, you can use it inside another function. To demon‐
strate, we’ll write functions that print the lyrics of “The Spam Song”:
Spam, Spam, Spam, Spam,
Spam, Spam, Spam, Spam,
Spam, Spam,
(Lovely Spam, Wonderful Spam!)
Spam, Spam,

We’ll start with the following function, which takes two parameters:
def repeat(word, n):
 print(word * n)

We can use this function to print the first line of the song, like this:
spam = 'Spam, '
repeat(Spam, 4)
# Spam, Spam, Spam, Spam, 

To display the first two lines, we can define a new function that uses repeat:
def first_two_lines():
 repeat(Spam, 4)
 repeat(Spam, 4)
first_two_lines()
# Spam, Spam, Spam, Spam,
# Spam, Spam, Spam, Spam, 

To display the last three lines, we can define another function, which also uses
repeat:
def last_three_lines():
  repeat(Spam, 2)
  print('(lovely Spam, Wonderfull Spam!)')
  repeat(Spam, 2)
last_three_lines()
# Spam, Spam,
# (Lovely Spam, Wonderful Spam!)
# Spam, Spam,

Finally, we can bring it all together with one function that prints the whole verse:
def repeat(word, n):
 print(word * n)
Spam = 'Spam, '
def first_two_lines():
 repeat(Spam, 4)
 repeat(Spam, 4)
def last_three_lines():
  repeat(Spam, 2)
  print('(lovely Spam, Wonderfull Spam!)')
  repeat(Spam, 2)
def print_verse():
 first_two_lines()
 last_three_lines()

print_verse()

# Spam, Spam, Spam, Spam, 
# Spam, Spam, Spam, Spam, 
# Spam, Spam, 
# (lovely Spam, Wonderfull Spam!)
# Spam, Spam, 

When we run print_verse, it calls first_two_lines, which calls repeat, which calls
print. That’s a lot of functions.

Of course, we could have done the same thing with fewer functions, but the point of
this example is to show how functions can work together.

# ==========================================
# 5. Repetition (p. 5)
# ==========================================
# Repetition
If we want to display that one verse If we want to display more than one verse, we can use a for statement. Here’s a simple
example:
for i in range(2):
 print(i)
# 0
# 1

different example
for i in range(10):
 print(i)
# 0
# 1
# 2
# 3
# 4
# 5
# 6
# 7
# 8
# 9

The first line is a header that ends with a colon. The second line is the body, which
has to be indented.

The first line starts with the keyword for, a new variable named i, and another key‐
word, in. It uses the range function to create a sequence of two values, which are 0
and 1. In Python, when we start counting, we usually start from 0.

When the for statement runs, it assigns the first value from range to i and then runs
the print function in the body, which displays 0.

 When it gets to the end of the body, it loops back around to the header, which is why
this statement is called a loop. The second time through the loop, it assigns the next
value from range to i, and displays it. Then, because that’s the last value from range,
the loop ends.

Here’s how we can use a for loop to print two verses of the song:
def repeat(word, n):
 print(word * n)
Spam = 'Spam, '
def first_two_lines():
 repeat(Spam, 4)
 repeat(Spam, 4)
def last_three_lines():
  repeat(Spam, 2)
  print('(lovely Spam, Wonderfull Spam!)')
  repeat(Spam, 2)
def print_verse():
 first_two_lines()
 last_three_lines()

for i in range(2):
 print("Verse", i)
 print_verse()
 print()

Verse 0
Spam, Spam, Spam, Spam, 
Spam, Spam, Spam, Spam, 
Spam, Spam, 
(lovely Spam, Wonderfull Spam!)
Spam, Spam, 

Verse 1
Spam, Spam, Spam, Spam, 
Spam, Spam, Spam, Spam, 
Spam, Spam, 
(lovely Spam, Wonderfull Spam!)
Spam, Spam, 

we can put loop inside a function. for example, print_n_verses takes a paremeter that is named n, which has to an integer, and display the given number verses:
def print_n_verses(n):
 for i in range(n):
 print_verse()
 print()

In this example, we don’t use (i) in the body of the loop, but there has to be a variable
name in the header anyway.

# ==========================================
# 6. Variable and Parameters are local (p. 6)
# ==========================================
When you create a variable inside a function, it is local, which means that it only
exists inside the function. For example, the following function takes two arguments,
concatenates them, and prints the result twice:
def cat_twice(part1, part2):
 cat = part1 + part2
 print_twice(cat)
 
 Here's an example that use it:
def cat_twice(part1, part2):
 cat = part1 + part2
 print_twice(cat)

def print_twice(cat):
 print(cat)
 print(cat)

line1 = 'Always look on the '
line2 = 'bright side of life.'
cat_twice(line1, line2)

Always look on the bright side of life.
Always look on the bright side of life.

When cat_twice runs, it creates a local variable named cat, which is destroyed when
the function ends. If we try to display it, we get a NameError:
print(cat)

NameError: name 'cat' is not defined

Outside of the function, cat is not defined.
Parameters are also local. For example, outside cat_twice, there is no such thing as
part1 or part2.

# ==========================================
# 7. Stack diagram (p. 7)
# ==========================================
