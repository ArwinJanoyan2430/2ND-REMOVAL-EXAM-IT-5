# Lab Exam — Campus Parking Fees (Python + Git) 

**Individual work · 1 hour & 30 mins · 100 points**

The campus parking office wants a program that records a driver's arrival
and prints a receipt at the exit. A driver pays for each hour started.
For example, a stay of 61 minutes costs two hours. Some drivers qualify for
a permit discount.

Use the Python statements you have practiced in class. You can write each script
from top to bottom without defining functions. You may consult your notes and
Python slides. Chat apps, AI tools and copying another student's work are prohibited.
Your instructor will check your commit times.

## Part A — Get set up (10 minutes)

1. Click **Fork** on GitHub to create your own copy. Keep the repository name.
2. Clone your fork. Replace YOUR-USERNAME with your GitHub username.

   ```bash
   git clone https://github.com/YOUR-USERNAME/Campus-Parking-Laboratory-Exam-Set-C.git
   cd Campus-Parking-Laboratory-Exam-Set-C
   ```

3. Set your real full name and the email you use for GitHub in this repository.
   You may use your GitHub-provided no-reply email.

   ```bash
   git config user.name "Juan Dela Cruz"
   git config user.email "your-github-email@example.com"
   ```

4. Run `git status` and `git log --oneline`. Check that you are on the main branch.

## Part B — The five tasks (90 minutes)

Read the instructions and sample output at the top of each file. Repair the
existing code in Task 1. For Tasks 2–5, keep the input lines and write your
answer under `# TODO`.

| File | Topic | Points |
| --- | --- | ---: |
| [task1_bughunt.py](task1_bughunt.py) | Fix an if / elif chain that classifies parking stays | 10 |
| [task2_strings.py](task2_strings.py) | Clean a plate number and build a parking ticket using indexing, slicing and f-strings | 15 |
| [task3_numbers.py](task3_numbers.py) | Convert minutes with `//` and `%`, then calculate hours billed and change | 15 |
| [task4_conditions.py](task4_conditions.py) | Apply a permit discount, enforce its limit and check payment | 25 |
| [task5_receipt.py](task5_receipt.py) | Print an exit receipt showing change or an unpaid balance | 15 |

### Test your work

Run this command from the repository folder. Some tests will fail until you
complete the tasks. A passing test is marked `ok`.

```bash
python -m unittest -v
```

To try a single program, run `python task3_numbers.py` and type one value per
line. On Windows, you can use `py` in place of `python`.

### Commit each task separately

After finishing a task, stage only its file and commit it before moving on.
For Task 1, replace the words in brackets with an explanation of the bug.

```bash
git add task1_bughunt.py
git commit -m "Fix parking stay labels [explain what was wrong]"
```

- Use a clear message for each task. For example, `Clean the plate number and generate the ticket code` describes Task 2.
- Leave the `tests/` folder unchanged. Do not squash, rewrite or delete your commits.
- Use `input()` without a prompt. Extra text changes the output the tests check.
- Follow the sample labels, spacing, capitalization and decimal places. Calculate the answers for the values entered. Your program must work for other valid inputs too.
- Use your own code from Tasks 2–4 when you write Task 5.

## Part C — Hand in (20 minutes)

1. Run the tests again. Check `git status` and `git log --oneline`. You should see at least five commits of your own.
2. Run `git push origin main`.
3. Open your fork on GitHub. Select **Contribute → Open pull request** and choose your instructor's main branch as the destination.
4. Use the title **Section - Surname, Firstname**, for example `9A - Dela Cruz, Juan`. Click **Create pull request**.
5. Show the submitted pull request to your instructor before leaving. Your work can be graded only once you submit the pull request.

## Grading (100 points)

| Criterion | Points |
| --- | ---: |
| Task 1 · Parking stay classification | 10 |
| Task 2 · Parking ticket | 15 |
| Task 3 · Time and hourly charges | 15 |
| Task 4 · Permit discounts and payment | 25 |
| Task 5 · Exit receipt | 15 |
| Separate commit for each task file | 10 |
| Clear commit messages, including the reason for the Task 1 fix | 4 |
| All your commits fall within the exam period | 3 |
| Pull request title follows the required format | 3 |
| **Total** | **100** |

Each task earns partial credit in proportion to its passing tests.
