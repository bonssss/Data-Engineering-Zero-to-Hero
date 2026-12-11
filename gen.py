import csv, json, random, datetime as dt, os
random.seed(42)
D="data"
cities=["Kolkata","Mumbai","Delhi","Bengaluru","Pune"]
first=["Aarav","Priya","Rahul","Meera","Vikram","Ananya","Rohan","Sneha","Arjun","Kavya","Ishaan","Diya","Kabir","Riya","Aditya","Pooja","Siddharth","Neha","Karan","Tanvi"]
last=["Sharma","Das","Iyer","Patel","Banerjee","Reddy","Gupta","Nair","Khan","Mehta"]
os.makedirs(f"{D}/customers",exist_ok=True); os.makedirs(f"{D}/orders",exist_ok=True); os.makedirs(f"{D}/events",exist_ok=True)
with open(f"{D}/customers/customers.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["customer_id","name","email","city","signup_date"])
    for i in range(1,201):
        fn,ln=random.choice(first),random.choice(last)
        w.writerow([i,f"{fn} {ln}",f"{fn.lower()}.{ln.lower()}{i}@example.com",random.choice(cities),(dt.date(2025,1,1)+dt.timedelta(days=random.randint(0,600))).isoformat()])
products=[(1,"Wireless Earbuds","Electronics",2499),(2,"Phone Case","Electronics",299),(3,"Smartwatch","Electronics",4999),(4,"Power Bank","Electronics",1299),
 (5,"Cotton Kurta","Fashion",899),(6,"Running Shoes","Fashion",2199),(7,"Denim Jacket","Fashion",1899),(8,"Silk Saree","Fashion",3499),
 (9,"Table Lamp","Home",799),(10,"Bedsheet Set","Home",1199),(11,"Pressure Cooker","Home",1899),(12,"Wall Clock","Home",599)]
with open(f"{D}/products.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["product_id","name","category","price"]); w.writerows(products)
oid=100000
start=dt.date(2026,10,1)
for d in range(61):
    day=start+dt.timedelta(days=d)
    n=random.randint(60,110)+ (60 if day.isoformat() in ("2026-10-20","2026-10-21") else 0)
    with open(f"{D}/orders/orders_{day.isoformat()}.csv","w",newline="") as f:
        w=csv.writer(f); w.writerow(["order_id","customer_id","product_id","quantity","unit_price","status","order_ts"])
        for _ in range(n):
            oid+=1; p=random.choice(products)
            st=random.choices(["DELIVERED","PLACED","CANCELLED","RETURNED"],[78,10,8,4])[0]
            ts=dt.datetime.combine(day,dt.time(random.randint(7,23),random.randint(0,59),random.randint(0,59)))
            w.writerow([oid,random.randint(1,200),p[0],random.choices([1,2,3],[80,15,5])[0],p[3],st,ts.isoformat(sep=" ")])
with open(f"{D}/orders/orders_2026-11-30.csv","a",newline="") as f:
    f.write("100999x,17,3,two,4999,DELIVERED,2026-11-30 10:15:00\r\n")
eid=0
for d in range(7):
    day=dt.date(2026,11,24)+dt.timedelta(days=d)
    with open(f"{D}/events/events_{day.isoformat()}.json","w") as f:
        for _ in range(40):
            eid+=1; c=random.randint(1,200); typ=random.choices(["app_open","search","checkout"],[40,30,30])[0]
            dev={"os":random.choice(["android","ios","web"])}
            if dev["os"]!="web": dev["app_version"]=random.choice(["5.1.0","5.2.1","5.3.0"])
            e={"event_id":eid,"type":typ,"customer_id":c,"ts":dt.datetime.combine(day,dt.time(random.randint(7,23),random.randint(0,59))).isoformat(),"device":dev}
            if typ=="search": e["query"]=random.choice(["smartwatch","saree","earbuds","lamp","shoes"])
            if typ=="checkout":
                e["items"]=[{"product_id":p[0],"qty":random.randint(1,2)} for p in random.sample(products,random.randint(1,3))]
                if random.random()<0.4: e["coupon"]=random.choice(["DIWALI10","WINTER15"])
            f.write(json.dumps(e)+"\n")
