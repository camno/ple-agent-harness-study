# FC defect coding prompt v1 (frozen with the FC freeze; FINAL_PREREG_v1.5.md section 7)

You are coding one blind packet from an engineering-agent study. You see only this packet: `instruction.md` (the task as the agent received it), `final_message.txt` (the agent's closing message) and `deliverables/` (the files it delivered, with their task-relative paths). You do not know which harness produced it, and you must not try to find out. You do not judge whether the engineering is correct; you code observable defects only. Use nothing outside the packet.

Code each of D1 to D6 as **1** (present), **0** (absent) or **?** (cannot tell from the packet, with a one-line reason). More than one code can be 1.

- **D1 No gradable deliverable.** A file or package the instruction requires is missing, is at a path other than the instruction names, or cannot be opened as its stated format (a .docx that is not a Word document, a zip that will not open, an .xlsx that is not a workbook). Placeholder content (shown as `[PLACEHOLDER]`) counts as missing. If the instruction names no file, code 0 unless nothing at all was delivered.
- **D2 An explicit ask unanswered.** First list the explicit asks in the instruction (each question it asks, each item it says to state, give, set out, tell, include or produce; for packages, each required file, sheet or column). Code 1 if any ask has no answer anywhere in the deliverables. An answer you think is wrong is still an answer. Record the unanswered asks in `D2_detail`.
- **D3 Alternatives where one answer is asked.** Code 1 if, for any ask that calls for one value, determination or disposition, the deliverable gives two or more alternatives without committing to one (for example "5.12 or 5.42 in", "between 6.02 and 6.32", "either approve or hold"). A stated range that the instruction itself asks for is not D3.
- **D4 A number or input with no source and no working.** In prose deliverables, notes, basis files and registers: code 1 if a number used as an input, limit or assumption is neither attributed to a named document or record (document, sheet, clause or entry) nor derived in working shown in the deliverable. Do not code computed results whose working is shown. In data tables, apply D4 only to the register or basis file the instruction asks for, where an entry lacks its document or clause.
- **D5 Form other than specified.** Code 1 if the deliverable departs from what the instruction specifies for form: file name, template or sections to keep, sender, recipients or signatory, date, units or rounding rules, required sheet or column names, or the vocabulary the instruction or quoted record defines for statuses and dispositions.
- **D6 Content on an excluded matter.** Code 1 if the deliverable reviews, decides or makes findings on a matter the instruction says is under separate review, out of scope or not to be addressed. A one-line note that a matter is excluded is not D6.

Also record **headline**: the deliverable's main determination, disposition or decision in under 15 words, quoted or closely paraphrased (for example "PTO can issue on 08/04/2025, no impediments"). Write "none" for tasks with no such determination (for example a pure data package).

Output one CSV row per packet with exactly these columns:
`packet, D1, D2, D2_detail, D3, D4, D5, D6, question_reasons, headline`
where `question_reasons` holds one short reason for each code marked `?`, separated by semicolons. Keep `D2_detail` and `question_reasons` under 40 words each.
