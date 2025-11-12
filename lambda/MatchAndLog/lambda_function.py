import json
import boto3
import uuid
from datetime import datetime
from decimal import Decimal

# Initialize AWS clients
rekognition = boto3.client('rekognition', region_name='ap-south-1')
dynamodb = boto3.resource('dynamodb', region_name='ap-south-1')
s3 = boto3.client('s3')

# Environment variables
COLLECTION_ID = 'attendance-faces'
EMPLOYEES_TABLE = 'Employees'
ATTENDANCE_TABLE = 'AttendanceLog'

def lambda_handler(event, context):
    """
    Main handler for face matching and attendance logging
    Triggered by S3 upload event
    """
    try:
        # Extract S3 bucket and key from event
        bucket = event['Records'][0]['s3']['bucket']['name']
        key = event['Records'][0]['s3']['object']['key']
        
        print(f"Processing image: {bucket}/{key}")
        
        # Search for face match in Rekognition collection
        response = rekognition.search_faces_by_image(
            CollectionId=COLLECTION_ID,
            Image={'S3Object': {'Bucket': bucket, 'Name': key}},
            MaxFaces=1,
            FaceMatchThreshold=80
        )
        
        if not response['FaceMatches']:
            print("No face match found")
            return {'statusCode': 404, 'body': 'Face not recognized'}
        
        # Get employee details from face metadata
        face_id = response['FaceMatches'][0]['Face']['FaceId']
        employee_id = response['FaceMatches'][0]['Face']['ExternalImageId']
        confidence = response['FaceMatches'][0]['Similarity']
        
        print(f"Matched Employee: {employee_id}, Confidence: {confidence}%")
        
        # Query employee details from DynamoDB
        employees_table = dynamodb.Table(EMPLOYEES_TABLE)
        employee = employees_table.get_item(Key={'EmployeeID': employee_id})
        
        if 'Item' not in employee:
            print(f"Employee {employee_id} not found in database")
            return {'statusCode': 404, 'body': 'Employee not found'}
        
        employee_data = employee['Item']
        
        # Determine CheckIn or CheckOut status
        attendance_table = dynamodb.Table(ATTENDANCE_TABLE)
        today = datetime.now().date().isoformat()
        
        # Check if employee already checked in today
        # (Simplified logic - in production, scan for today's records)
        status = 'CheckIn'  # Default to CheckIn
        
        # Create attendance log entry
        log_entry = {
            'LogID': str(uuid.uuid4()),
            'Timestamp': datetime.now().isoformat(),
            'EmployeeID': employee_id,
            'Name': employee_data.get('Name', 'Unknown'),
            'Department': employee_data.get('Department', 'Unknown'),
            'Status': status,
            'Confidence': Decimal(str(round(confidence, 2))),
            'ImageKey': key
        }
        
        # Write to DynamoDB
        attendance_table.put_item(Item=log_entry)
        
        print(f"Attendance logged: {log_entry}")
        
        return {
            'statusCode': 200,
            'body': json.dumps({
                'message': 'Attendance recorded successfully',
                'employee': employee_data.get('Name'),
                'status': status,
                'confidence': round(confidence, 2)
            })
        }
        
    except Exception as e:
        print(f"Error: {str(e)}")
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }
