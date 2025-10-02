from decimal import Decimal
from django.db.models import Sum
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from configapp.models import Order, OrderItem, Employee,Client

class EmployeeStatisticsAPIView(APIView):
    def get(self, request, pk, year, month):
        if not (1 <= month <= 12):
            return Response({"error": "month 1 dan 12 gacha bo'lishi kerak"}, status=status.HTTP_400_BAD_REQUEST)

        orders = Order.objects.filter(
            employee_id=pk,
            created_at__year=year,
            created_at__month=month
        )
        employee = get_object_or_404(Employee,pk = pk)


        unique_clients = orders.values("client").distinct().count()
        total_products = OrderItem.objects.filter(order__in=orders).aggregate(total=Sum("quantity"))["total"] or 0
        total_sales = sum((order.total_amount for order in orders), Decimal('0'))

        data = {
            "employee_id": pk,
            "employee_name": employee.full_name,
            "month": month,
            "year": year,
            "unique_clients": unique_clients,
            "total_products": total_products,
            "total_sales": str(total_sales),
        }
        return Response(data)
class EmployeeStatisticsAPIView2(APIView):
    def get(self, request, year, month):
        if not (1 <= month <= 12):
            return Response(
                {"error": "month 1 dan 12 gacha bo'lishi kerak"},
                status=status.HTTP_400_BAD_REQUEST
            )

        employees = Employee.objects.all()
        results = []

        for employee in employees:
            orders = Order.objects.filter(
                employee=employee,
                created_at__year=year,
                created_at__month=month
            )

            unique_clients = orders.values("client").distinct().count()
            total_products = OrderItem.objects.filter(order__in=orders).aggregate(total=Sum("quantity"))["total"] or 0
            total_sales = sum((order.total_amount for order in orders), Decimal('0'))

            results.append({
                "employee_id": employee.id,
                "employee_name": employee.full_name,
                "month": month,
                "year": year,
                "unique_clients": unique_clients,
                "total_products": total_products,
                "total_sales": str(total_sales),
            })

        return Response(results)


class ClientStatisticsAPIView3(APIView):
    def get(self,request,year,pk,month):
        if not (1 <= month <= 12):
            return Response({"error": "month 1 dan 12 gacha bo'lishi kerak"}, status=status.HTTP_400_BAD_REQUEST)
        client = get_object_or_404(Client,pk = pk)
        orders = Order.objects.filter(
            client=client,
            created_at__year=year,
            created_at__month=month
        )
        total_products = OrderItem.objects.filter(order__in=orders).aggregate(total=Sum("quantity"))["total"] or 0
        total_sales = sum((order.total_amount for order in orders), Decimal('0'))

        data = {
            "client_id": client.id,
            "client_name": client.full_name,
            "month": month,
            "year": year,
            "total_products": total_products,
            "total_sales": str(total_sales),
        }
        return Response(data)




