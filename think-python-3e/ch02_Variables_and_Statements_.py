# ==========================================
# 1. Variables and statement (p. 1)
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

# Arguments
