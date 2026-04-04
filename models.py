from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List
from enum import Enum


class EmailCategory(str, Enum):
    BILLING = "billing"
    TECHNICAL = "technical"
    GENERAL = "general"
    COMPLAINT = "complaint"
    FEATURE_REQUEST = "feature_request"


class Priority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


class Department(str, Enum):
    BILLING_DEPT = "billing_dept"
    TECH_SUPPORT = "tech_support"
    GENERAL_SUPPORT = "general_support"
    ESCALATION_TEAM = "escalation_team"
    PRODUCT_TEAM = "product_team"


PRIORITY_ORDER = {
    Priority.LOW: 0,
    Priority.MEDIUM: 1,
    Priority.HIGH: 2,
    Priority.URGENT: 3,
}


class EmailTriageAction(BaseModel):
    email_id: str = Field(..., description="ID of the email being triaged")
    category: str = Field(
        ...,
        description="Category: billing, technical, general, complaint, feature_request",
    )
    priority: str = Field(
        ..., description="Priority: low, medium, high, urgent"
    )
    department: str = Field(
        ...,
        description="Department: billing_dept, tech_support, general_support, escalation_team, product_team",
    )
    response: Optional[str] = Field(
        None, description="Drafted response text (required for hard task)"
    )


class EmailTriageObservation(BaseModel):
    email_id: str = Field(..., description="ID of the current email")
    subject: str = Field(..., description="Email subject line")
    body: str = Field(..., description="Email body content")
    sender: str = Field(..., description="Sender name and email")
    timestamp: str = Field(..., description="When the email was received")
    pending_count: int = Field(..., description="Remaining emails in queue")
    step: int = Field(..., description="Current step number")
    task_id: str = Field(..., description="Current task identifier")
    require_response: bool = Field(
        False, description="Whether a drafted response is required"
    )
    feedback: Optional[str] = Field(
        None, description="Feedback from the previous action"
    )
    done: bool = Field(False, description="Whether the episode is complete")
    reward: Optional[float] = Field(
        None, description="Reward from the previous action"
    )


class StepResult(BaseModel):
    observation: Dict[str, Any]
    reward: float = 0.0
    done: bool = False
    info: Dict[str, Any] = Field(default_factory=dict)


class ResetResult(BaseModel):
    observation: Dict[str, Any]
    reward: Optional[float] = None
    done: bool = False


class EnvState(BaseModel):
    episode_id: Optional[str] = None
    task_id: Optional[str] = None
    step_count: int = 0
    emails_processed: int = 0
    total_emails: int = 0
    cumulative_reward: float = 0.0
    correct_categories: int = 0
    correct_priorities: int = 0
    correct_routings: int = 0


class TaskConfig(BaseModel):
    task_id: str
    difficulty: str
    num_emails: int
    require_response: bool
    description: str
    category_weight: float = 1.0
    priority_weight: float = 0.0
    routing_weight: float = 0.0
    response_weight: float = 0.0


class EmailRecord(BaseModel):
    id: str
    subject: str
    body: str
    sender: str
    timestamp: str
    ground_truth: Dict[str, Any]
