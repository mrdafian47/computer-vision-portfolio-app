# Functional Requirements

Each requirement has a stable ID for traceability.

  ------------------------------------------------------------------------
  ID                      Requirement              Priority
  ----------------------- ------------------------ -----------------------
  FR-001                  The system shall display Must
                          a homepage containing    
                          the available CV         
                          categories.              

  FR-002                  The system shall allow a Must
                          visitor to open a        
                          category/algorithm page  
                          from its card.           

  FR-003                  The system shall provide Must
                          a description of the     
                          selected algorithm and   
                          its inputs.              

  FR-004                  The system shall allow   Must
                          image upload through a   
                          browser form.            

  FR-005                  The system shall reject  Must
                          each image larger than 2 
                          MiB.                     

  FR-006                  The system shall         Must
                          validate the actual      
                          image content and        
                          supported format.        

  FR-007                  The system shall reject  Must
                          empty, malformed, or     
                          corrupted images.        

  FR-008                  The system shall enforce Must
                          configured image         
                          dimension and            
                          pixel-count limits.      

  FR-009                  The system shall         Must
                          validate algorithm       
                          parameters on the        
                          server.                  

  FR-010                  The system shall invoke  Must
                          the selected algorithm   
                          from the independent     
                          `opencv/` package.       

  FR-011                  The system shall return  Must
                          an appropriate processed 
                          image or visualization.  

  FR-012                  The system shall display Must
                          the original and         
                          processed result for     
                          image transformations.   

  FR-013                  The system shall provide Must
                          a download action for    
                          the processed output.    

  FR-014                  The system shall display Must
                          understandable           
                          validation and           
                          processing errors.       

  FR-015                  The system shall not     Must
                          require user             
                          authentication.          

  FR-016                  The system shall avoid   Must
                          permanent retention of   
                          uploaded and processed   
                          images.                  

  FR-017                  The system shall clean   Must
                          up disk-backed temporary 
                          files after success or   
                          failure.                 

  FR-018                  The system shall provide Should
                          a processing/loading     
                          state in the browser.    

  FR-019                  The system shall provide Should
                          client-side upload       
                          preview where practical. 

  FR-020                  The system shall support Must
                          responsive layouts for   
                          mobile and desktop.      

  FR-021                  The system shall support Pending
                          ORB feature matching     
                          with two images if the   
                          proposed two-upload      
                          workflow is approved.    

  FR-022                  The system shall provide Must
                          a grayscale histogram    
                          visualization for the    
                          histogram category.      

  FR-023                  The system shall handle  Must
                          no-face and              
                          no-descriptor/no-match   
                          outcomes without         
                          crashing.                
  ------------------------------------------------------------------------

## Algorithm-specific behavior

-   Resize: produce an image at a validated scale or target dimensions.
-   Contour detection: detect contours with validated retrieval and
    approximation settings, and render them on the image.
-   Grayscale histogram: calculate one-channel intensity distribution
    and render a histogram.
-   Gaussian noise: add configurable Gaussian noise with bounded
    parameters.
-   Gaussian blur: apply a validated odd-sized kernel and supported
    sigma.
-   CLAHE: apply contrast-limited adaptive histogram equalization,
    normally on an appropriate luminance channel.
-   Haar Cascade: detect faces using a valid cascade classifier.
-   ORB: detect keypoints/descriptors and match two images; handle
    absent descriptors.
-   Morphology: apply a selected supported morphological operation with
    validated kernel/iteration settings.
-   Scaling: resize an image by validated horizontal and vertical scale
    factors.

## Acceptance

A functional requirement is accepted when its corresponding test passes
and its user-visible behavior is documented.
