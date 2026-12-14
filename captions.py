"""Build stable subtitle masks from the player's verified disc copies."""
import cv2 as cv
import av
import numpy as np

# Half-open, zero-based intervals within restored footage only.
EN = [(2366,2467),(2519,2657),(3233,3279),(3667,3842),(3842,3952),
      (3956,4142),(4388,4468),(4478,4586),(4590,4830),(4836,4960),
      (4973,5085),(5085,5234),(5234,5318),(6813,6968),(6992,7138),
      (7700,7805),(9100,9144),(9165,9224)]
JP = [(2386,2477),(2515,2537),(2593,2654),(3233,3261),(3670,3749),
      (3750,3881),(3882,3941),(3955,4016),(4045,4146),(4389,4435),
      (4436,4570),(4584,4630),(4644,4705),(4706,4810),(4824,4930),
      (4944,5005),(5019,5065),(5066,5110),(5139,5200),(5201,5338),
      (6807,7003),(7017,7139),(7700,7712),(7729,7769),(9088,9137),(9157,9200)]

def cues(file, intervals, make):
    # Median across the line suppresses moving highlights and compression noise.
    result = {}
    with av.open(str(file)) as movie:
        frames = enumerate(movie.decode(video=0))
        for start,end in intervals:
            sample = set(np.linspace(start,end-1,11,dtype=int))
            rows = []
            for i,f in frames:
                if i in sample:
                    rows.append(f.to_ndarray(format="yuv420p")[328:432].copy())
                if i == end-1:
                    break
            if len(rows)!=len(sample):
                raise ValueError(f"Missing subtitle samples at frame {start}")
            data = make(np.median(rows,axis=0).astype(np.uint8))
            if not np.any(data[0]):
                raise ValueError(f"Missing subtitle at frame {start}")
            result.update(dict.fromkeys(range(start,end),data))
    return result

def japanese(y):
    mask=np.zeros_like(y)
    for a,b in [(24,53),(57,88)]:
        row=y[a:b]
        if (row[:,120:392]>170).sum()<30:
            continue
        core=(row>160).astype(np.uint8)
        mask[a:b]=cv.dilate(core,np.ones((3,3),np.uint8))
    mask=cv.dilate(mask,cv.getStructuringElement(cv.MORPH_ELLIPSE,(7,7)))
    return mask,cv.resize(mask,(256,52),interpolation=cv.INTER_AREA)

def english(src):
    ink=np.zeros_like(src)
    for a,b in [(19,39),(45,67)]:
        row=src[a:b]
        core=(row>178).astype(np.uint8)
        if core.sum()<60 or core[:,130:382].sum()<15:continue
        ink[a:b]=np.where(cv.dilate(core,np.ones((3,3),np.uint8)),row,0)
    alpha=np.clip((ink.astype('f')-48)/186,0,1)
    outline=cv.GaussianBlur(cv.dilate(alpha,cv.getStructuringElement(cv.MORPH_ELLIPSE,(5,5))),(5,5),.85)
    return alpha,outline,cv.resize(np.maximum(alpha,outline*.8),(256,52),interpolation=cv.INTER_AREA)

class Captions:
    def __init__(self,us,jp):
        self.en=cues(us,EN,english)
        self.jp=cues(jp,JP,japanese)

    def restore(self,i,frame):
        if i not in self.jp and i not in self.en:
            return frame
        base=frame.to_ndarray(format="yuv420p")
        y=base[328:432]
        planes=base[448:].reshape(2,224,256)[:,164:216]
        if i in self.jp:
            mask,cm=self.jp[i]
            y[:]=cv.inpaint(y,mask,3,cv.INPAINT_NS)
            for c in planes:c[:]=cv.inpaint(c,cm,2,cv.INPAINT_NS)
        if i in self.en:
            alpha,outline,opacity=self.en[i]
            y[:]=np.rint((16+(y.astype('f')-16)*(1-.86*outline))*(1-alpha)+235*alpha)
            for c in planes:c[:]=np.rint(c*(1-opacity)+128*opacity)
        return av.VideoFrame.from_ndarray(base,format="yuv420p")
