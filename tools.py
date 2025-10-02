#!/usr/bin/env python
# coding: utf-8

# In[ ]:


get_ipython().run_cell_magic('writefile', 'tools.py', 'import functools\n\n# Another decorator version\ndef check_file(func):\n    @functools.wraps(func)\n    def inner(*args, **kwargs):\n        if not args[1]:\n            raise ValueError("Input path is missing")\n        return func(*args, **kwargs)\n    return inner\n')

