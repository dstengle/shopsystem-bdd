- **work batch done refuses a task that leaves a Python file over the size limit** (i1343, batches r300): where the
  context's settings hold the code rule `size`, a task whose change touches a Python file over 300 lines is refused,
  naming the file and its line count, with the reason `Python file exceeding the size limit`.
