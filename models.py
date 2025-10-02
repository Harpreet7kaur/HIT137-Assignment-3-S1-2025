#!/usr/bin/env python
# coding: utf-8

# In[ ]:


get_ipython().run_cell_magic('writefile', 'ai_models.py', 'from transformers import pipeline\n\n# Base class (Inheritance)\nclass ModelBase:\n    def execute(self, file):\n        raise NotImplementedError("execute() must be implemented in subclass")\n\n# Polymorphism + Overriding\nclass ImageGenModel(ModelBase):\n    def __init__(self):\n        # Encapsulation (private var)\n        self.__model = "runwayml/stable-diffusion-v1-5"\n        self.pipe = pipeline("text-to-image", model=self.__model)\n\n    def execute(self, file):\n        with open(file, "r") as f:\n            text = f.read()\n        img = self.pipe(text)\n        return f"Image created successfully → {img}"\n\nclass ImageDetectModel(ModelBase):\n    def __init__(self):\n        self.__model = "google/vit-base-patch16-224"\n        self.pipe = pipeline("image-classification", model=self.__model)\n\n    def execute(self, file):\n        res = self.pipe(images=file)\n        return f"Detected objects → {res}"\n')

