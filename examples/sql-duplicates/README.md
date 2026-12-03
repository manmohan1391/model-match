# Example: fix a query that lists students twice

1. `/model-match` picked Haiku for five student tasks (run 1 of the student test), and gave this agent file: [study-solver.md](study-solver.md).
2. We saved it as `~/.claude/agents/study-solver.md` and asked, in a new Claude Code session:

   > Use the study-solver agent to fix this query. Each student should appear only once: SELECT s.name FROM students s JOIN marks m ON m.student_id = s.id;

3. Claude Code passed the request to the agent, which ran on Haiku (`claude-haiku-5-5` in the session log). The answer:

> Fixed. The join returned one row per mark, so students with several marks showed up several times. `EXISTS` only checks whether a student has at least one mark, so each student comes back once:
>
> ```sql
> SELECT s.id, s.name
> FROM students s
> WHERE EXISTS (SELECT 1 FROM marks m WHERE m.student_id = s.id);
> ```
>
> - **Same rows as before:** you still get only students with at least one mark, like the original inner join.
> - **Why `s.id` is included:** two different students can have the same name. `DISTINCT s.name` would merge them into one row, and keeping the id stops that.
> - **Other option:** `SELECT DISTINCT s.id, s.name FROM students s JOIN marks m ON m.student_id = s.id;` gives the same result.
>
> I haven't run either query against your data.

4. We ran both queries on a small table where Anu and Zoya each have two marks:
   - before: Anu, Anu, Zoya, Zoya
   - after: Anu, Zoya

Run on 2 December 2026, once.
