# ==========================================
# 2. Variables (p. 1)
# ==========================================
# variables and function
N = 23
print(n - 3) # 20
pi = 3.141592653589793
print(round(pi)) # 3
print(pi * 2) # 6.283185307179586
message = 'And now for something completely different'
print(mesagge) # And now for something completely different
print(len(message)) # 42

# ==========================================
# 2. State Diagrams (p. 2)
# ==========================================
A common way to represent variables on paper is to write the name with an arrow
pointing to its value:
n ---> 17
pi ---> 3.141592653589793
message ---> 'And now for something completely different
This kind of figure is called a state diagram because it shows what state each of the
variables is in (think of it as the variable’s state of mind). We’ll use state diagrams
throughout the book to represent a model of how Python stores variables and their
values.

# ==========================================
# 3. Variable Names (p. 3)
# ==========================================
# Variable Names
Variable names can be as long as you like. They can contain both letters and numbers,
but they can’t begin with a number. It is legal to use uppercase letters, but it is conven‐
tional to use only lowercase for variable names.
The only punctuation that can appear in a variable name is the underscore character,
_. It is often used in names with multiple words, such as your_name or air
speed_of_unladen_swallow.

# illegal variables symbol or name
If you give a variable an illegal name, you get a syntax error. The name million! is
illegal because it contains punctuation:
million! = 1000000

 Cell In[15], line 1
 million! = 1000000
 ^
SyntaxError: invalid syntax

76trombones is illegal because it starts with a number:
76trombones = 'big parade'

 Cell In[16], line 1
 76trombones = 'big parade'
 ^
SyntaxError: invalid decimal literal

class is also illegal, but it might not be obvious why:
 class = 'Self-Defence Against Fresh Fruit'

 Cell In[17], line 1
 class = 'Self-Defence Against Fresh Fruit'
 ^
SyntaxError: invalid syntax

It turns out that class is a keyword, which is a special word used to specify the struc‐
ture of a program. Keywords can’t be used as variable names.
Here’s a complete list of Python’s keywords:
False await else import pass
None break except in raise
True class finally is return
and continue for lambda try
as def from nonlocal while
assert del global not with
async elif if or yield
You don’t have to memorize this list. In most development environments, keywords
are displayed in a different color; if you try to use one as a variable name, you’ll know
Red = mean keyword
 
# ==========================================
# 4. The import Statement (p. 4)
# ==========================================
# import statement
In order to use some Python features, you have to import them. For example, the fol‐
lowing statement imports the math module:

import math

A module is a collection of variables and functions. The math module provides a
variable called pi that contains the value of the mathematical constant denoted π. We
can display its value like this:

print(math.pi) # 3.141592653589793

To use a variable in a module, you have to use the dot operator (.) between the name
of the module and the name of the variable.

he math module also contains functions. For example, sqrt computes square roots:
print(math.sqrt(25)) # 5.0

And pow raises one number to the power of a second number:
print(math.pow(5, 2)) # 25

at this point we've seen two ways to use the power. first is the math.pow or operator ** ,either one is fine but most the tine the operator is used more often

# ==========================================
# 5. Expressions and Statements (p. 5)
# =========================================
# Expressions and Statements
combinement of many expression:
import math
n = 16
print(19 + n + (round(math.pi) * 2)) # 41

We have also seen a few kinds of statements.
A statement is a unit of code that has an
effect, but no value. For example, an assignment statement creates a variable and
gives it a value, but the statement itself has no value:
n = 17

Similarly, an import statement has an effect—it imports a module so we can use the
values and functions it contains—but it has no visible effect:
import math

Computing the value of an expression is called evaluation. Running a statement is
called execution.

# ==========================================
# 6. The print function (p. 6)
# =========================================
# print function
When you evaluate an expression, the result is displayed:
n = 17
print(n + 1) # 18

but if you evaluate more than one expression, only the last one is displayed:
n = 17
print(n + 2) # 19 doesn't work for me
print(n + 3) # 20 both are displayed

To display more than one value, you can use the print function:
n = 17
print(n+2) # 19
print(n+3) # 20

It also works with floating-point numbers and strings:

import math 
print('The value of pi is approximately')
print(math.pi)
# The value of pi is approximately
# 3.141592653589793

You can also use a sequence of expressions separated by commas:
import math 
print('The value of pi is approximately', math.pi) # The value of pi is approximately 3.141592653589793
(Notice that the print function puts a space between the values)

# ==========================================
# 7. Arguments (p. 7)
# =========================================
# Arguments
When you call a function, the expression in parentheses is called an argument. Nor‐
mally I would explain why, but in this case the technical meaning of a term has
almost nothing to do with the common meaning of the word, so I won’t even try.

Some of the functions we’ve seen so far take only one argument, like int:
print(int('101')) # 101

Some take two, like math.pow:
import math 
print(math.pow(5, 2)) # 25.0 

Some can take additional arguments that are optional. For example, int can take a
second argument that specifies the base of the number:
print(int('101', 2)) # 5
(The sequence of digits 101 in base 2 represents the number 5 in base 10).

round also takes an optional second argument, which is the number of decimal places
to round off to:
import math
print(round(math.pi, 3)) # 3.142 (the behind is three because there is a 3, argument making it only showing three decimals)

Some functions can take any number of arguments, like print:
print('Any', 'number', 'of', 'arguments') # Any number of arguments

If you call a function and provide too many arguments, that’s a TypeError:
float('123.0', 2) # TypeError: float expected at most 1 argument, got 2

If you provide too few arguments, that’s also a TypeError:
import math 
print(math.pow(2)) # TypeError: pow expected 2 arguments, got 1

And if you provide an argument with a type the function can’t handle, that’s a Type
Error, too:
import math
print(math.sqrt('123')) # TypeError: must be real number, not str

This kind of checking can be annoying when you are getting started, but it helps you
detect and correct errors.

# ==========================================
# 8. Comments (p. 8)
# =========================================
# Comments
As programs get bigger and more complicated, they will be harder to read. fornal language are dense different than natural language and is it often difficult to look at a piece of code and figure out
what it is doing and why.

For this reason, it is a good idea to add notes to your programs to explain in natural
language what the program is doing. These notes are called comments, and they start
with the # symbol (e.g) :
# number of seconds in 42:42
seconds = 42 * 60 + 42

In this case, the comment appears on a line by itself. You can also put comments at
the end of a line:
miles = 10 / 1.61 # 10 kilometers in miles

Everything from the # to the end of the line is ignored—it has no effect on the execu‐
tion of the program.Comments are most useful when they document non-obvious
features of the code. It is reasonable to assume that the reader can figure out what the
code does; it is more useful to explain why.

This comment is redundant with the code and useless:
v = 8 # assign 8 to v TRASHHHHHHHHHHH

This comment contains useful information that is not in the code:
v = 8 # velocity in miles per hour (GOOOOOODDDDD)

Good variable names can reduce the need for comments, but long names can make
complex expressions hard to read, so there is a trade-off.

# ==========================================
# 9. Debugging (p. 9)
# =========================================
# Debugging 
Three kinds of errors can occur in a program: syntax errors, runtime errors, and
semantic errors. It's useful to distinguish among them in order to track them down
more quickly (three type of error):

Syntax error (the most classic)
  “Syntax” refers to the structure of a program and the rules about that structure. If
  there is a syntax error anywhere in your program, Python does not run the pro‐
  gram. It displays an error message immediately

Runtime error
  If there are no syntax errors in your program, it can start running. But if some‐
  thing goes wrong, Python displays an error message and stops. This type of error
  is called a runtime error. It is also called an exception because it indicates that
  something exceptional has happened.

Semantic error
  The third type of error is “semantic,” which means related to meaning. If there is
  a semantic error in your program, it runs without generating error messages, but
  it does not do what you intended. Identifying semantic errors can be tricky
  because it requires you to work backward by looking at the output of the pro‐
  gram and trying to figure out what it is doing

# The example of the three error
1. As we’ve seen, an illegal variable name is a syntax error:
million! = 1000000

ell In[43], line 1
 million! = 1000000
 ^
SyntaxError: invalid syntax

2. If you use an operator with a type it doesn’t support, that’s a runtime error:
'126' / 3
TypeError: unsupported operand type(s) for /: 'str' and 'int'

3. Finally, here’s an example of a semantic error. Suppose we want to compute the aver‐
age of 1 and 3, but we forget about the order of operations and write this:
1 + 3 / 2
2.5
(When this expression is evaluated, it does not produce an error message, so there is
no syntax error or runtime error. But the result is not the average of 1 and 3, so the
program is not correct. This is a semantic error because the program runs but it
doesn’t do what’s intended.)

# ==========================================
# 10. Glossary (p. 10)
# =========================================
# Glossary
variable: A name that refers to a value.

assignment statement: A statement that assigns a value to a variable.

 state diagram: A graphical representation of a set of variables and the values they
refer to.

keyword: A special word used to specify the structure of a program.

import statement: A statement that reads a module file and creates a module object.

 module: A file that contains Python code, including function definitions and some‐
times other statements.

 dot operator: The operator, ., used to access a function in another module by speci‐
fying the module name followed by a dot and the function name.

statement: One or more lines of code that represent a command or action.

evaluate: Perform the operations in an expression in order to compute a value.

execute: Run a statement and do what it says.

argument: A value provided to a function when the function is called. Each argu‐
ment is assigned to the corresponding parameter in the function.

comment: Text included in a program that provides information about the program
but has no effect on its execution.

 runtime error: An error that causes a program to display an error message and exit.
exception: An error that is detected while the program is running.

 semantic error: An error that causes a program to do the wrong thing, but not to
display an error message.

# ==========================================
# 11. Exercises (p. 11)
# =========================================
# Exercises
 1. We’ve seen that n = 17 is legal. What about 17 = n?
17 = n
print(n)
# SyntaxError:
17 = n
    ^^
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?

2. How about x = y = 1?
x = y = 1
print(x) # 1 (same as the oppsite)

x = y = 1
print(x, y) # 1 1 (same as the oppsite)

3. In some languages every statement ends with a semicolon (;). What happens if
you put a semicolon at the end of a Python statement?

3. In some languages every statement ends with a semicolon (;). What happens if
you put a semicolon at the end of a Python statement?
SKIBIDI = 38;
print(SKIBIDI) # 38 ( work the same as normal statemetn would do)

4. What if you put a period at the end of a statement?
SKIBIDI = 38.
print(SKIBIDI) # 38.0 (become a floating number)

5. What happens if you spell the name of a module wrong and try to import maath?
import maath
print(maath.sqrt(20))
# ModuleNotFoundError:
Traceback (most recent call last):
  File "c:\Users\user\Downloads\punya royyan\Project Oxford🎓\Program coding\test.py", line 1, in <module>
    import maath
ModuleNotFoundError: No module named 'maath'

Part 1. The volume of a sphere with radius r is 4/3πr3. What is the volume of a sphere
with radius 5? Start with a variable named radius and then assign the result to a vari‐
able named volume. Display the result. Add comments to indicate that radius is in
centimeters and volume is in cubic centimeters.

radius = 5 # in centimeters
volume  = (4/3) * 3.14159 * (radius ** 5) # in cubic centimeters
print (volume) # 13089.958333333332 

Part 2. A rule of trigonometry says that for any value of x, (cos x)^2 + (sin x)^2 = 1.Let’s see if it’s true for a specific value of x like 42 
Create a variable named x with this value. Then use math.cos and math.sin to com‐
pute the sine and cosine of x, and the sum of their squares.
The result should be close to 1. It might not be exactly 1 because floating-point arith‐
metic is not exact—it is only approximately correct
 
import math
x = 42
print((math.cos(x)**2 + math.sin(x)**2)) # 1.0 (floating number)

Part 3. In addition to pi, the other variable defined in the math module is e, which
represents the base of the natural logarithm, written in math notation as e. If you are
not familiar with this value, ask a virtual assistant “What is math.e?” Now let’s com‐
pute e2 three ways:
1. Use math.e and the exponentiation operator (**).
2. Use math.pow to raise math.e to the power 2.
3. Use math.exp, which takes as an argument a value, x, and computes ex.
You might notice that the last result is slightly different from the other two. See if you
can find out which is correct.

import math
print(math.e ** 2) # 20.085536923187664 "not same" ✕

import math
print(math.pow(math.e, 2)) # 7.3890560989306495 "same" ✓

import math
x = 2
print(math.exp(x)) # 7.38905609893065 "same" ✓
