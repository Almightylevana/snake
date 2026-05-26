  # Snake                                                                                                                                                                                          
                  
  Classic Snake game built for learning purpose, with pygame, i built simple but smooth gameplay experience, no passing walls, score and top score functionality, it was fun and quick small side project.                                                                                                                                                             
                  
  ## Run it                                                                                                                                                                                        
                  
  pip install pygame

  python snake.py

                                                                                                                                                                                                   
  ## The bugs I found
                                                                                                                                                                                                   
  1. Reversing direction passed through the body. Fixed with an "are these
     directions opposite" check.
  2. Pressing UP then LEFT super fast still passed through. Took me a minute                                                                                                                       
     to figure out — multiple keypresses in one frame were updating the                                                                                                                            
     direction before the snake actually moved. Fix was to validate against                                                                                                                        
     the LAST APPLIED direction, not the latest keystroke.                                                                                                                                         
                                                                                                                                                                                                   
  Made me think about input state vs game state being separate things. 