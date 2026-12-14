from pydantic import BaseModel, field_validator
from typing import List

class LoginRequest(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

class MatrixRequest(BaseModel):
    matrix_a: List[List[float]]
    matrix_b: List[List[float]]

    @field_validator("matrix_a", "matrix_b")
    @classmethod
    def validate_matrix(cls, v):
        if not v or not all(isinstance(row, list) for row in v):
            raise ValueError("La matriz debe ser una lista bidimensional")
        cols = len(v[0])
        if any(len(row) != cols for row in v):
            raise ValueError("Cada fila de la matriz debe tener la misma longitud")
        return v

class MatrixResponse(BaseModel):
    result: List[List[float]]

class UserInfo(BaseModel):
    id: int
    username: str

    class Config:
        from_attributes = True