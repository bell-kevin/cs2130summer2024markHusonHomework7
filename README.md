<a name="readme-top"></a>

# 

![p](https://github.com/bell-kevin/cs2130summer2024markHusonHomework7/blob/main/picture.PNG)

Program - Manipulating Bits: Sets and Set Operations

Due: Tue May 28, 2024 11:59pmDue: Tue May 28, 2024 11:59pm

Ungraded, 50 Possible Points50 Points Possible

Attempt

Submitted on May 24, 2024 1:11pmSubmitted on May 24, 2024 1:11pm

NEXT UP: Review Feedback

Attempt 1 Score:N/A

Unlimited Attempts Allowed

Purpose: To demonstrate the ability to represent data, such as sets, using bit-strings and to perform the appropriate logical operations on those representations to compute the desired results.

This program should be written in Java, C++, Python, or C.

Discussion: A bit string is a sequence of bits used to store or represent values. In this case, each bit represents a digit from 0 to 9. As a result, the bit position can be used as the value representation while the value represents whether that digit is a member of the set. For example, using a 16 bit integer to store our set, the binary representation of the set {0, 3, 5} would be:

00000000000101001

which would be the decimal integer value 41. Note bits 0, 3, and 5 are all set to 1, indicating set membership.

For this assignment you will write a program that reads elements of a two sets from the keyboard and display the results of operations on those sets.

Given subsets A and B of a universal set with 10 elements {0, 1, 2, 3, 4, 5, 6, 7, 8, 9}, write a C, C++, or Java program that uses bit strings to find the results of set operations: complement, union, intersection, difference, and symmetric difference.  You should refer to this document

for help.

Note: You must use integers to represent the sets. Things that are NOT integers: arrays of anything, strings, pre-defined library classes. You should declare one integer for the set A and one integer for the set B. Create one function/method for each operation to be performed.

The program will be tested with the following pairs of set data:

Set A = {0 1 2 3 4 5}

Set B = {3 4 5 6 7 8 9}

Set A = {3 4 5 3}

Set B = {1 2 3 4}

Set A = {0 2 4 6 8}

Set B = {1 3 5 7 9}

Set A = { }

Set B = {1 5 9}

Input must be read from prompts on the keyboard (which can be provided through input redirection). The number of elements in the set should come first, followed by the elements in that set. Repeated elements should not cause problems and elements outside the appropriate range should generate an error message. Here is a sample program for Windows, you must run it on the command line, bitstring.exe

Download bitstring.exe

The input portion of your program MUST follow prompts like:

CS 2130 - Computational Structures  Waldo Wildcat

This program reads in the values of two sets and displays
the results of several operations on the sets.

Please enter the number of elements in set A: 3

Please enter element 1: 0

Please enter element 2: 23

Value entered is not allowed, please try again.

Please enter element 2: 2

Please enter element 3: 9

Please enter the number of elements in set B: 0

The sets may contain anywhere from zero to ten elements.  You need to ensure the set element values entered are between 0 and 9, but you must not test if a value has already been entered.  Output results should be clearly displayed with appropriate labeling. An example of a typical output format is given here:

Input Sets

Set A = {0,1,2}

Set B = {2,3,4}

Complement of A = {3,4,5,6,7,8,9}
Union of A and B = {0,1,2,3,4}

Intersection of A and B = {2}

Difference of A and B = {0,1}

Symmetric Difference of A and B = {0,1,3,4} 

Once you have completed your program and tested it with the sets above, submit your source code file for grading.
Sets Using Bitstrings		

Sets Using Bitstrings

Criteria	Ratings	Pts

Program compiles without errors and uses INTEGERS for the sets
	
10 pts

Full Marks

8 pts

Program requires minor corrections to compile

4 pts

Program requires major modificaitons to compile

0 pts

Needs to be rewritten to use INTEGERS properly
	
/ 10 pts

Correct use of C/C++/Java statements
	
5 pts

Full Marks

3 pts

Program line lengths are excessive, reducing readability

0 pts

No Marks
	
/ 5 pts

Program logic clear and concise
	
5 pts

Full Marks

3 pts

Redundant code, poor design, lacks functions/methods

2 pts

Copy and paste errors, no modifications to copied code causes errors

0 pts

Program does not use INTEGERS

Program uses an array, vector, pre-defined bit string or other language tool for the sets
	
/ 5 pts

Program appropriately commented
	
10 pts

Full Marks

8 pts

Program header complete with minimal inline comments

5 pts

Program is missing required header comments, including name, but good inline comments

3 pts

Minimal header with minimal inline comments

0 pts

No Marks
	
/ 10 pts

Program uses INTEGERS and executes according to specifications:
	
6 pts

Full Marks

5 pts

General functionality correct, with minor errors in program results

4 pts

Program input is poorly designed

0 pts

Does not execute or does not use INTEGERS
	
/ 6 pts

Accommodates appropriate range of inputs:
	
3 pts

Full Marks

0 pts

No Marks
	
/ 3 pts

Outputs are formatted and easy to read:
	
3 pts

Full Marks

0 pts

No Marks
	
/ 3 pts

Test Input #1 - Results are correct
	
2 pts

Full Marks

1 pts

No more than two result values is incorrect

0 pts

No Marks
	
/ 2 pts

Test Input #2 - Results are correct
	
2 pts

Full Marks

1 pts

No more than two result values is incorrect

0 pts

No Marks
	
/ 2 pts

Test Input #3 - Results are correct
	
2 pts

Full Marks

1 pts

No more than two result values is incorrect

0 pts

No Marks
	
/ 2 pts

Test Input #4 - Results are correct
	
2 pts

Full Marks

1 pts

No more than two result values is incorrect

0 pts

No Marks
	
/ 2 pts

Total Points: 0

--------------------------------------------------------------------------------------------------------------------------
== We're Using GitHub Under Protest ==

This project is currently hosted on GitHub.  This is not ideal; GitHub is a
proprietary, trade-secret system that is not Free and Open Souce Software
(FOSS).  We are deeply concerned about using a proprietary system like GitHub
to develop our FOSS project. I have a [website](https://bellKevin.me) where the
project contributors are actively discussing how we can move away from GitHub
in the long term.  We urge you to read about the [Give up GitHub](https://GiveUpGitHub.org) campaign 
from [the Software Freedom Conservancy](https://sfconservancy.org) to understand some of the reasons why GitHub is not 
a good place to host FOSS projects.

If you are a contributor who personally has already quit using GitHub, please
email me at **bellKevin@pm.me** for how to send us contributions without
using GitHub directly.

Any use of this project's code by GitHub Copilot, past or present, is done
without our permission.  We do not consent to GitHub's use of this project's
code in Copilot.

![Logo of the GiveUpGitHub campaign](https://sfconservancy.org/img/GiveUpGitHub.png)

<p align="right">(<a href="#readme-top">back to top</a>)</p>
