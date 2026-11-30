# Prompt log

Student name:

Student number:

## Tools

AI tool and model used: ChatGPT Luna 6

AI help with drafting tests in Part 1 (which tests, and what you changed), or "None": Explained unittest conventions and helped error checking.

## Step 1: Baseline

Tests passing with the baseline prompt: _0_ of _41_

Observations: The baseline prompt version failed without starting because of using different class names from the test library file.
It's necessary to confirm the names of your key variables, classes and their public methods and attributes before generating code

## Step 2: Iterations

Copy this block for each iteration.

### Iteration 1

Prompt, in full:

```
Write Python classes for a library that lends out items. There should be an LibraryItem
class that stores an ID number and a title, and two subclasses, Book and DVD.
A Book also stores its author and a DVD stores its length in minutes.

Each item can be checked out with borrow(date) and checked back in with
return_item(date), where the dates are datetime.date objects. If someone tries to
check out an item that is already checked out, the method should raise a LoanError.
date in this piece of code will be represent by positive integers, no need to import date class.

Books can be borrowed for two weeks and DVDs for one week. If an item is
returned late, return_item should return the fine: 20 cent for each day a book is
late capped by 5 Euro and 1 euro for each day capped by 10 Euro if a DVD is late.

override __str__ method that prints the details of the item.
the following file is the unit test for this piece of code, please try to generate code that pass all of the test at once. Make sure you read the file and requirements first.
```

Tests passing afterwards: _41_ of _41_

What you will change in the next prompt, and why: 
This iteration passed all the tests, there are no critical errors happening during the test. 
I can add some PEP8 requirments and generate some comments for more clarity of the code.

### Iteration 2

Prompt, in full:

```

```

## Changes to my tests after Part 1

List each change and the reason, or write "None".
add more boundary test to fines, realized after rereading the requirements that just below cap test is needed.
Add a space before "[on loan]", because ChatGPT noticed this and suggested it is more tidy.

## Continuous integration (optional)

Repository link or screenshot of a passing run:
https://github.com/MyComputerYuta/CS2513-assignment-2

## Declaration

I wrote and reviewed the tests in test_library.py before generating any implementation. AI assistance with the tests, if any, is listed in this log. Every prompt I used in Part 2 is recorded here in full. Any change to my tests after Part 1 is listed with its reason.

Signed: Yuci Ma

Date: 2026/11/30
