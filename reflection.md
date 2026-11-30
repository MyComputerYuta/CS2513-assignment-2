
The test file was very useful in this assignment. The code generated from my first revised prompt passed all 41 tests. I was pleased with the result, but I also wondered whether my tests were too limited. Passing the tests means that the code works for the cases I considered, but it does not mean that I have covered every requirement or edge case.

I used ChatGPT to explain unittest conventions and help with error checking when writing the tests. I also used it to generate the implementation. The baseline prompt failed without starting the tests because it used different class names from the test file. I realised that it is necessary to confirm the names of classes and methods and describe the requirements clearly before generating code. After updating the prompt and giving ChatGPT the test file, all tests passed.

After rereading the requirements, I added boundary tests for fines just below the cap. I also added a space before "[on loan]" after ChatGPT suggested it would be more tidy. AI was useful for suggestions, but I still needed to check them and decide what to change.

In future, I will review the requirements and think about more edge cases, instead of relying only on passing tests. I will also check AI-generated code and make sure I understand how it works.