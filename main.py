""" FastAPI intro Module"""

from typing import List, Union
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(
    title = "Tea API",
    description = "A simple API for managing a list of teas.",
    version = "1.0.0"
)

class Tea(BaseModel):
    """
    Tea Pydantic Model for request and response body.
    """
    id: int = Field(..., description = "Unique identifier for the tea.")
    name: str = Field(..., max_length = 50)
    origin: str = Field(..., max_length = 50)

teas: List[Tea] = []

# --- Helper Function ---
def find_tea_index(tea_id: int) -> Union[int, None]:
    """
    Finds the index of a tea in the list by its ID.
    Args:
        tea_id
    """
    for index, tea in enumerate(teas):
        if tea.id == tea_id:
            return index
    return None

# --- Routes ---
@app.get("/", summary = "Root/Health Check")
def read_root():
    """
    Default API home route. Shows a welcome message
    """
    return {
        "message": "Welcome to Tea API"
    }

# READ operation
@app.get("/teas", response_model = List[Tea], summary = "Get all teas")
def get_teas():
    """
    Retrieves a list of all teas currently in the database.
    """
    return teas

# CREATE operation
@app.post("/teas", response_model=Tea, status_code=status.HTTP_201_CREATED, summary="Add a new tea")
def add_tea(tea: Tea):
    """
    Adds a new tea to the database. Requires ID, name, and origin.
    Returns the newly created tea object.
    """
    if find_tea_index(tea.id) is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Tea with ID {tea.id} already exists."
        )
    teas.append(tea)
    return tea

# UPDATE operation
@app.put("/teas/{tea_id}", response_model=Tea, summary="Update an existing tea")
def update_tea(tea_id: int, updated_tea: Tea):
    """
    Updates the data for an existing tea record identified by its ID. 
    The ID in the URL must match the ID of the updated tea object.
    """
    index = find_tea_index(tea_id)
    if index is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Tea with ID {tea_id} not found."
        )
    if updated_tea.id != tea_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="The ID in the URL must match the ID in the request body."
        )
    teas[index] = updated_tea
    return updated_tea

# DELETE operation
@app.delete("/teas/{tea_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Delete a tea")
def delete_tea(tea_id: int):
    """
    Deletes the tea record identified by its ID.
    Returns a 204 No Content on successful deletion.
    """
    index = find_tea_index(tea_id)
    if index is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"Tea with ID {tea_id} not found."
        )
    teas.pop(index)
