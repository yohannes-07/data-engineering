resource "local_file" "homework" {
  content  = "Practicing Terraform workflow locally."
  filename = "practice.txt"
}

resource "local_file" "sample_data" {
  content  = "Simulating a BigQuery dataset resource."
  filename = "dataset_mock.txt"
}
