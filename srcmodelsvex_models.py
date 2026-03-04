"""
Pydantic models for VEX data structures.
Ensures type safety and validation throughout the ecosystem.
"""
from datetime import datetime
from typing import List, Dict, Optional, Any
from enum import Enum
from pydantic import BaseModel, Field, validator
import hashlib
import json


class EmotionalState(str, Enum):
    """Defined emotional states for consistent classification"""
    OPTIMISTIC = "optimistic"
    AGGRESSIVE = "aggressive"
    DEFENSIVE = "defensive"
    EXPLORATORY = "exploratory"
    RESTING = "resting"
    ADAPTIVE = "adaptive"
    UNCERTAIN = "uncertain"


class ContextTag(str, Enum):
    """Contextual tags for system state"""
    ADVERSARIAL_TRAINING_ACTIVE = "Adversarial Training Active"
    MARKET_SENTIMENT_ANALYSIS = "Market Sentiment Analysis"
    STRATEGY_OPTIMIZATION = "Strategy Optimization"
    RISK_MANAGEMENT_ACTIVE = "Risk Management Active"
    REVENUE_GENERATION = "Revenue Generation"
    SYSTEM_MAINTENANCE = "System Maintenance"
    EMERGENCY_RESPONSE = "Emergency Response"


class VitalsPacket(BaseModel):
    """Core data packet structure for VEX streaming"""
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    cpu_load: float = Field(..., ge=0, le=100, description="CPU utilization percentage")
    ram_load: