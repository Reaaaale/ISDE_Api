from typing import List
from fastapi import Request


class ClassificationForm:
    def __init__(self, request: Request):
        self.request: Request = request
        self.errors: List[str] = []
        self.image_id: str = ""
        self.model_id: str = "" 
    """Load data from the form asynchronously.""" 
    async def load_data(self):
        form= await self.request.form()
        self.image_id = form.get("image_id", "")
        self.model_id = form.get("model_id", "")
        
    """Check if the form data is valid."""    
    def is_valid(self) -> bool:
        if not self.image_id or not isinstance (self.image_id, str):
            self.errors.append("Invalid image ID.")
        if not self.model_id or not isinstance (self.model_id, str):
            self.errors.append("Invalid model ID.")
            return True
        return False
