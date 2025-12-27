import os 
import cv2

input="Videos"
output="Grayscales"
scalingFactor=0.5
for filename in os.listdir(input):
    videoPath=os.path.join(input,filename)
    outputPath=os.path.join(output,filename)

    video=cv2.VideoCapture(videoPath)

    if not video.isOpened():
        print(filename," : not a video \n Continuing next file...")
        continue

    fps=video.get(cv2.CAP_PROP_FPS)
    w=int(video.get(cv2.CAP_PROP_FRAME_WIDTH)*scalingFactor)
    h=int(video.get(cv2.CAP_PROP_FRAME_HEIGHT)*scalingFactor)
    # print(fps," ",w," ",h)
    writer=cv2.VideoWriter(outputPath,cv2.VideoWriter_fourcc(*"mp4v"),fps,(w,h))
    
    while True:
        success,frame=video.read()
        if not success:
            break


        height=int(frame.shape[0]*scalingFactor)
        width=int(frame.shape[1]*scalingFactor)
        finalImg=cv2.resize(frame,(width,height))
        # grayFrame=frame
        writer.write(finalImg)
    
    video.release()
    writer.release()        
    print(f"Saved {filename} successfully")


