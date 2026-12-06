# Database ERD

## MVP decision

The MVP does not need application database tables for images, processing
jobs, user accounts, or result history.

Django may use its standard SQLite database for framework/application
infrastructure such as migrations and sessions if enabled. No uploaded
image bytes or processed image files should be stored as persistent
database records.

## Logical data flow (not a persistent ERD)

``` mermaid
flowchart LR
    Upload[Uploaded image bytes]
    Decode[Decoded NumPy array]
    Process[OpenCV processing]
    Encode[Encoded result bytes]
    Browser[Browser preview / download]

    Upload --> Decode --> Process --> Encode --> Browser
```

## Persistent entities

  -------------------------------------------------------------------------
  Entity                  MVP status              Notes
  ----------------------- ----------------------- -------------------------
  User                    Not required            Public anonymous access

  UploadedImage           Not required            Do not persist uploaded
                                                  image records

  ProcessingJob           Not required            Synchronous request
                                                  processing

  ProcessingResult        Not required            Return result to browser;
                                                  no history

  Category                Static application data Can be represented in
                                                  Python
                                                  configuration/templates

  Algorithm               Static application data Can be represented in
                                                  Python
                                                  configuration/templates
  -------------------------------------------------------------------------

## Future consideration

If a future requirement introduces accounts, saved histories, or
asynchronous jobs, design explicit retention, deletion, access-control,
and storage rules before adding database models. Do not add persistence
merely for architectural completeness.
