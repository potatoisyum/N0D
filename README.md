# Planner
A thing I'm making to help me plan stuff

## Structure
* users
    * Userid 
        * Primary Key
        * Just tracks discord ids for what people do what and access for the database
* efforts
    * Effortid
        * Primary Key
        * Marks an Effort with an id that can then be used as a blueprint to create entrys
    * Userid
        * Foreign key -> Userid in users
        * A list of userids that can clone or edit this effort
    * Time
        * The unix timestamp for when this effort was made which is utilized for tracking the progress of certain efforts
    * Quantity
        * A field to measure the progress of an effort or what is completed in an effort (it is a path string to an information folder that contains json files)
* entrys
    * Userid
        * Foreign key -> Userid in users
        * Says who can access this entry for efforts 
    * Time 
        * When an entry is made
    * Effortid
        * Foreign key -> Effortid in efforts
        * The effort that is the blueprint for this entry
    * Quantity 
        * A field to measure the progress of an entry (path string to information folder that conatins json files)

# Bullet points
* Efforts
    * Title 
    * Description
    