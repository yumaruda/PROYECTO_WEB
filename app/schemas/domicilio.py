from pydantic import BaseModel
from typing import Optional

class DomicilioCreate(BaseModel):
    calle: str
    num_exterior: str
    num_interior: Optional[str]
    colonia: str
    alcaldia: str
    estado: str
    cp: str
    referencia: Optional[str]

class DomicilioUpdate(BaseModel):
    calle: Optional[str]
    num_exterior: Optional[str]
    num_interior: Optional[str]
    colonia: Optional[str]
    alcaldia: Optional[str]
    estado: Optional[str]
    cp: Optional[str]
    referencia: Optional[str]

class DomicilioResponse(BaseModel):
    id_domicilio: int
    calle: str
    num_exterior: str
    num_interior: Optional[str]
    colonia: str
    alcaldia: str
    estado: str
    cp: str
    referencia: Optional[str]

    class Config:
        orm_mode = True



