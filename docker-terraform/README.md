#### **Question 1: Docker Python Version**

**Command:**

```bash
docker run -it --entrypoint bash python:3.13
pip --version

```

**Answer:** `25.3`

---

#### **Question 2: Docker Networking**

**Logic:** In Docker Compose, containers use the service name and internal port to communicate.
**Answer:** `db:5432 and postgres:5432`

---

#### **Question 3: Counting Short Trips**

**SQL Script:**

```sql
SELECT count(*) 
FROM green_taxi_trips
WHERE lpep_pickup_datetime >= '2025-11-01' 
  AND lpep_pickup_datetime < '2025-12-01'
  AND trip_distance <= 1;

```

**Answer:** `8,007` 

---

#### **Question 4: Longest Trip Day**

**SQL Script:**

```sql
SELECT DATE(lpep_pickup_datetime) AS day, MAX(trip_distance) AS dist
FROM green_taxi_trips
WHERE trip_distance < 100
GROUP BY 1
ORDER BY dist DESC LIMIT 1;

```

**Answer:** `"2025-11-14"	88.03` 

---

#### **Question 5: Biggest Pickup Zone**

**SQL Script:**

```sql
SELECT z."Zone", SUM(t.total_amount) AS total
FROM green_taxi_trips t
JOIN zones z ON t."PULocationID" = z."LocationID"
WHERE DATE(t.lpep_pickup_datetime) = '2025-11-18'
GROUP BY 1
ORDER BY total DESC LIMIT 1;

```

**Answer:** `East Harlem North`

---

#### **Question 6: Largest Tip**

**SQL Script:**

```sql
SELECT z_drop."Zone", MAX(t.tip_amount) AS max_tip
FROM green_taxi_trips t
JOIN zones z_pick ON t."PULocationID" = z_pick."LocationID"
JOIN zones z_drop ON t."DOLocationID" = z_drop."LocationID"
WHERE z_pick."Zone" = 'East Harlem North'
  AND t.lpep_pickup_datetime >= '2025-11-01' 
  AND t.lpep_pickup_datetime < '2025-12-01'
GROUP BY 1
ORDER BY max_tip DESC LIMIT 1;

```

**Answer:** `Yorkville West`

---

#### **Question 7: Terraform Workflow**

**Logic:** Init (setup) -> Apply (execute) -> Destroy (delete).
**Answer:** `terraform init, terraform apply -auto-approve, terraform destroy`


### Terraform Practice (WSL Local)

To verify the Terraform workflow without a GCP account, I used the **local provider** to manage files as infrastructure.

#### **1. Configuration (`main.tf`)**

```hcl
resource "local_file" "homework" {
  content  = "Practicing Terraform workflow locally."
  filename = "practice.txt"
}

resource "local_file" "sample_data" {
  content  = "Simulating a BigQuery dataset resource."
  filename = "dataset_mock.txt"
}

```

---

#### **2. Workflow Commands**

1. **Initialize** (Download plugins):
```bash
terraform init

```


2. **Apply** (Create resources automatically):
```bash
terraform apply -auto-approve

```


3. **Destroy** (Delete all resources):
```bash
terraform destroy

```




