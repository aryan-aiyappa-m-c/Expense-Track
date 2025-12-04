from flask import Blueprint, request, jsonify
from .models import db, Expense, Category, Budget
from datetime import datetime
from sqlalchemy import func

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    return jsonify({"message":"Expense Tracker API", "routes":["/expenses","/categories","/budgets","/reports/monthly"]})

@main_bp.route('/categories', methods=['GET','POST'])
def categories():
    if request.method=='POST':
        name = request.json.get('name')
        if not name:
            return jsonify({"error":"name required"}),400
        cat = Category(name=name)
        db.session.add(cat)
        db.session.commit()
        return jsonify({"id":cat.id,"name":cat.name}),201
    cats = Category.query.all()
    return jsonify([{"id":c.id,"name":c.name} for c in cats])

@main_bp.route('/expenses', methods=['GET','POST'])
def expenses():
    if request.method=='POST':
        data = request.json
        amt = float(data.get('amount',0))
        cat_id = data.get('category_id')
        desc = data.get('description','')
        if not cat_id or amt<=0:
            return jsonify({"error":"category_id and positive amount required"}),400
        e = Expense(amount=amt, category_id=cat_id, description=desc)
        db.session.add(e)
        db.session.commit()
        # check budget alert
        month = e.created_at.strftime('%Y-%m')
        total = db.session.query(func.sum(Expense.amount)).filter(
            Expense.category_id==cat_id,
            func.strftime('%Y-%m', Expense.created_at)==month
        ).scalar() or 0
        budget = Budget.query.filter_by(category_id=cat_id, month=month).first()
        if budget and total>budget.amount:
            # simple alert: return field 'alert'
            return jsonify({"id":e.id,"alert":"Budget exceeded for month"}),201
        return jsonify({"id":e.id}),201
    exps = Expense.query.order_by(Expense.created_at.desc()).limit(100).all()
    return jsonify([{"id":x.id,"amount":x.amount,"category_id":x.category_id,"description":x.description,"created_at":x.created_at.isoformat()} for x in exps])

@main_bp.route('/budgets', methods=['GET','POST'])
def budgets():
    if request.method=='POST':
        data=request.json
        cat_id = data.get('category_id')
        month = data.get('month')
        amount = float(data.get('amount',0))
        if not cat_id or not month or amount<=0:
            return jsonify({"error":"category_id, month and positive amount required"}),400
        b = Budget(category_id=cat_id, month=month, amount=amount)
        db.session.add(b)
        db.session.commit()
        return jsonify({"id":b.id}),201
    bs = Budget.query.all()
    return jsonify([{"id":b.id,"category_id":b.category_id,"month":b.month,"amount":b.amount} for b in bs])

@main_bp.route('/reports/monthly', methods=['GET'])
def monthly_report():
    # expects ?month=YYYY-MM
    month = request.args.get('month')
    if not month:
        return jsonify({"error":"month required as YYYY-MM"}),400
    rows = db.session.query(Expense.category_id, func.sum(Expense.amount)).filter(
        func.strftime('%Y-%m', Expense.created_at)==month
    ).group_by(Expense.category_id).all()
    result = []
    for cat_id, total in rows:
        cat = Category.query.get(cat_id)
        budget = Budget.query.filter_by(category_id=cat_id, month=month).first()
        result.append({
            "category": cat.name if cat else str(cat_id),
            "spent": float(total),
            "budget": budget.amount if budget else None,
            "within_budget": (budget.amount is None) or (total<=budget.amount)
        })
    return jsonify(result)
