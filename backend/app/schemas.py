from pydantic import BaseModel, Field, ConfigDict
class FlowInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    duration: float = Field(ge=0)
    src_bytes: float = Field(ge=0)
    dst_bytes: float = Field(ge=0)
    packet_count: int = Field(ge=0)
    failed_logins: int = Field(ge=0)
    syn_count: int = Field(ge=0)
    unique_dst_ports: int = Field(ge=0, le=65535)
    connection_rate: float = Field(ge=0)
