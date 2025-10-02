#!/usr/bin/env python
# coding: utf-8

# In[ ]:


get_ipython().run_cell_magic('writefile', 'main.py', 'from app import StudentApp\n\nif __name__ == "__main__":\n    gui = StudentApp()\n    gui.launch()\n')

