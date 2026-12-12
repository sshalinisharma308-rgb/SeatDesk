from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.services import reports

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


@router.get("/1")
def report_1(db: Session = Depends(get_db)):
    return reports.get_report_1(db)


@router.get("/2")
def report_2(db: Session = Depends(get_db)):
    return reports.get_report_2(db)


@router.get("/3")
def report_3(db: Session = Depends(get_db)):
    return reports.get_report_3(db)


@router.get("/4")
def report_4(db: Session = Depends(get_db)):
    return reports.get_report_4(db)


@router.get("/5")
def report_5(db: Session = Depends(get_db)):
    return reports.get_report_5(db)