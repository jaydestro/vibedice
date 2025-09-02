import uuid
from datetime import datetime
from azure.cosmos import exceptions
from config.cosmos_config import cosmos_config

class NameModel:
    def __init__(self):
        # Don't initialize container in __init__ to avoid startup errors
        self.container = None
    
    def _get_container(self):
        """Lazy initialization of container"""
        if not self.container:
            self.container = cosmos_config.get_container()
        return self.container
    
    def create_name(self, name_data):
        """Create a new name entry"""
        try:
            # Validate input
            if not name_data or not name_data.get('name'):
                raise ValueError("Name is required")
            
            # Create document
            document = {
                'id': str(uuid.uuid4()),
                'name': name_data['name'].strip(),
                'created_at': datetime.utcnow().isoformat(),
                'updated_at': datetime.utcnow().isoformat()
            }
            
            # Insert into Cosmos DB
            result = self._get_container().create_item(body=document)
            return result
            
        except exceptions.CosmosResourceExistsError:
            raise ValueError("Name entry already exists")
        except exceptions.CosmosHttpResponseError as e:
            raise Exception(f"Database error: {e}")
        except Exception as e:
            raise Exception(f"Failed to create name: {str(e)}")
    
    def get_all_names(self):
        """Get all name entries"""
        try:
            query = "SELECT * FROM c ORDER BY c.created_at DESC"
            items = list(self._get_container().query_items(
                query=query,
                enable_cross_partition_query=True
            ))
            return items
            
        except exceptions.CosmosHttpResponseError as e:
            raise Exception(f"Database error: {e}")
        except Exception as e:
            raise Exception(f"Failed to retrieve names: {str(e)}")
    
    def get_name_by_id(self, name_id):
        """Get a specific name entry by ID"""
        try:
            item = self._get_container().read_item(item=name_id, partition_key=name_id)
            return item
            
        except exceptions.CosmosResourceNotFoundError:
            return None
        except exceptions.CosmosHttpResponseError as e:
            raise Exception(f"Database error: {e}")
        except Exception as e:
            raise Exception(f"Failed to retrieve name: {str(e)}")
    
    def update_name(self, name_id, name_data):
        """Update an existing name entry"""
        try:
            # Get existing item
            existing_item = self.get_name_by_id(name_id)
            if not existing_item:
                raise ValueError("Name not found")
            
            # Validate input
            if not name_data or not name_data.get('name'):
                raise ValueError("Name is required")
            
            # Update document
            existing_item['name'] = name_data['name'].strip()
            existing_item['updated_at'] = datetime.utcnow().isoformat()
            
            # Update in Cosmos DB
            result = self._get_container().replace_item(item=name_id, body=existing_item)
            return result
            
        except ValueError:
            raise
        except exceptions.CosmosHttpResponseError as e:
            raise Exception(f"Database error: {e}")
        except Exception as e:
            raise Exception(f"Failed to update name: {str(e)}")
    
    def delete_name(self, name_id):
        """Delete a name entry"""
        try:
            # Check if item exists
            existing_item = self.get_name_by_id(name_id)
            if not existing_item:
                raise ValueError("Name not found")
            
            # Delete from Cosmos DB
            self._get_container().delete_item(item=name_id, partition_key=name_id)
            return True
            
        except ValueError:
            raise
        except exceptions.CosmosHttpResponseError as e:
            raise Exception(f"Database error: {e}")
        except Exception as e:
            raise Exception(f"Failed to delete name: {str(e)}")
    
    def search_names(self, search_term):
        """Search names by partial match"""
        try:
            if not search_term:
                return self.get_all_names()
            
            query = "SELECT * FROM c WHERE CONTAINS(LOWER(c.name), LOWER(@search_term)) ORDER BY c.created_at DESC"
            items = list(self._get_container().query_items(
                query=query,
                parameters=[{"name": "@search_term", "value": search_term}],
                enable_cross_partition_query=True
            ))
            return items
            
        except exceptions.CosmosHttpResponseError as e:
            raise Exception(f"Database error: {e}")
        except Exception as e:
            raise Exception(f"Failed to search names: {str(e)}")
