Python 3.10.2 (tags/v3.10.2:a58ebcc, Jan 17 2022, 14:12:15) [MSC v.1929 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
x=20
print(x)
20
print(type(x))
<class 'int'>
x=20.6
print(type(x))
<class 'float'>
x=1j
print(type(x))
<class 'complex'>
x="hello world"
print(x)
hello world
print(typr(x))
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    print(typr(x))
NameError: name 'typr' is not defined. Did you mean: 'type'?
print(type(x))
<class 'str'>
x=("apple","banana","mango")
print(x)
('apple', 'banana', 'mango')
print(x)
('apple', 'banana', 'mango')
print(type(x))
<class 'tuple'>
x=range(6)
