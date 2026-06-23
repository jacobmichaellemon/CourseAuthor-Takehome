# List Comprehension

You may be familiar with iterables in python such as:

- List `["rune arrows", "magic shortbow, "air runes"]`
- Tuple `("March to the Holy City", "Boots Mighty General", "Confronting Ballan: The Serpent God")`
- Set `{1, 2, 3, 4, 5}` 

Often times, we will need to filter or transform the data held within these types which may take a few steps to do if we iterate over them using for loops.
Using for loops we would:

1. create an new empty list the hold the transformed or filtered data
`newList = []`
2. iterate through each piece of the original list
3. append each item to the new list depending on a condtion
```python
for gear in inventory:
    if "important" in item:
        newList.append(item)
```

If our filtering or transformation is relatively simple, python offers a power solution called List Comprehension. 
With it, we can transform the data with a single line of code!

The syntax for List Comprehension is as follows:

`newList = [expression for item in iterable if condition == True]`

`newList` is the new list being created
`expression` is the transformation being performed on the items
`for item in iterable` is the reference to the orignal iterable
`if condition == True` is an optional addition to filter our results

## Assigment
Our inventory in BootScape is full of random items and we want to be able to easily see all of our dragon items that we have in our inventory in all upper case. 
Finish the upper_and_filter_dragon() function using list comprension so that it only returns items that conatin the word "dragon" in all upper case. 

Use pythons built in list function .upper to capitalize all the items.