# enumerate() in Python

Enumeration in python allows us to convert iterable data types (list, tuple, set, string) into an index along with a value. It even allows us to set a starting value.

- List 
```python
    input = enumerate(["Harry Potter", "James Bond", "Indiana Jones"])
    output => [(0, "Harry Potter"), (1, "James Bond"), (2, "Indiana Jones")] 
```
- Tuple with starting value index set to 1
```python
input = enumerate(("Dalmation One", "Dalmation Two", "Dalmation Three"), start=1) 
output => [(1, "Dalmation One"), (2, "Dalmation Two"), (3, "Dalmation Three")]
```
The function enumerate is as follows:
`enumerate(iterable, start)`

Where `iterable` is a collection of data and `start` is an optional value that can be set to change where the index starts counting on the collection.

## Assigment
Boots is at again. He wants to process this weeks log files and says its urgent. There are logs containing errors but we do not know which ones. 
He wants us to use pythons enumerate() to handle the issues pronto! Using enumeration, it will allow us to pinpoint exactly which lines the errors are on.
Boots made is clear that he wants us to start on index 1 for readability. The logs will be given to us in a tuple of strings. Finish the function to find
out what lines the errors are on by looping through the data using enumerate. Return a list of tuples with the index of the line with the error along with the corresponding values.