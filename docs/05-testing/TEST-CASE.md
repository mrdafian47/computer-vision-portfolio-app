# Test Cases

Use generated test images where possible. Do not rely on private user
images.

  -----------------------------------------------------------------------------------------
  ID                Scenario                 Steps / input      Expected result
  ----------------- ------------------------ ------------------ ---------------------------
  TC-001            Homepage loads           GET `/`            HTTP success; category
                                                                cards are visible

  TC-002            Category navigation      Open each category Correct category page loads
                                             card               

  TC-003            Algorithm information    Open algorithm     Description, input, and
                                             page               parameter controls are
                                                                shown

  TC-004            Valid image upload       Submit a valid     Request is accepted
                                             supported image    
                                             under limit        

  TC-005            Upload at size limit     Submit a file of   Size check accepts it;
                                             exactly 2,097,152  image validation still
                                             bytes, if valid    applies
                                             image fixture can  
                                             be constructed     

  TC-006            Oversized upload         Submit image       Request rejected with clear
                                             larger than        message / appropriate
                                             2,097,152 bytes    status

  TC-007            Spoofed extension        Non-image bytes    Rejected
                                             named `.jpg`       

  TC-008            Unsupported format       Submit unsupported Rejected
                                             media              

  TC-009            Corrupt or empty file    Submit zero-byte   Rejected without crash
                                             and corrupt image  

  TC-010            Excessive dimensions     Submit image       Rejected before expensive
                                             exceeding          processing
                                             configured         
                                             pixel/dimension    
                                             limit              

  TC-011            Invalid parameters       Submit             Validation error; algorithm
                                             out-of-range or    not invoked
                                             malformed values   

  TC-012            Algorithm dispatch       Submit valid input Correct OpenCV module is
                                             for each category  called

  TC-013            Result encoding          Process valid      Valid output bytes and
                                             image              image content type returned

  TC-014            Original/result display  Complete           Both images/results are
                                             processing         clearly labeled and visible

  TC-015            Download result          Activate download  Correct processed image
                                                                downloads with safe
                                                                filename

  TC-016            Safe error message       Cause controlled   No traceback, secret, or
                                             processing failure internal path shown

  TC-017            Anonymous access         Open pages without Public pages and processing
                                             login/session      form are accessible

  TC-018            No persistent image      Process an image   No permanent upload/result
                    retention                and inspect        record or file remains
                                             configured         
                                             storage/database   

  TC-019            Cleanup on error and     Exercise success   Temporary files are removed
                    success                  and forced         in both cases
                                             processing failure 
                                             with temp storage  
                                             enabled            

  TC-020            Loading state            Submit processing  UI indicates work is in
                                             form               progress and avoids
                                                                misleading duplicate
                                                                submission

  TC-021            Local preview            Select supported   Preview appears without
                                             image              uploading it first, if
                                                                implemented

  TC-022            Responsive layout        Check narrow and   Controls and comparison
                                             wide viewports     remain usable

  TC-023            ORB missing second image Submit only one    Controlled validation error
                                             image to the two-image   
                                             flow                    

  TC-024            ORB no descriptors       Submit unsuitable  Controlled no-match result;
                                             but valid image    no crash
                                             pair               

  TC-025            Grayscale histogram      Submit valid image Histogram has expected
                                                                bins/data and renders

  TC-026            No face detected         Submit image with  Clear no-face result; no
                                             no detectable face crash

  TC-027            No ORB match / no        Submit valid       Controlled result/error
                    descriptors              images without     
                                             usable descriptors 

  TC-028            CSRF enforcement         Submit POST        Request rejected when CSRF
                                             without valid CSRF middleware is enabled
                                             token              

  TC-029            Cache policy             Inspect            `Cache-Control: no-store`
                                             image/result       or documented equivalent
                                             response headers   

  TC-030            Algorithm independence   Import and call    Function works without
                                             algorithm without  Django dependency
                                             Django request     
                                             context            

  TC-031            Keyboard/accessibility   Navigate form with Controls are labeled and
                                             keyboard and       keyboard operable
                                             inspect            
                                             labels/focus       
  -----------------------------------------------------------------------------------------

## Test data

Create deterministic fixtures: - Small RGB image with known
dimensions. - Grayscale gradient. - Synthetic geometric shapes for
morphology/contours if later added. - Noise tests with fixed random
seeds where practical. - Face/no-face fixture only where licensing and
test reliability permit.

## Execution

Run Django tests:

``` bash
python manage.py test
```

Add focused unit tests for algorithm modules using the project's chosen
test framework.
