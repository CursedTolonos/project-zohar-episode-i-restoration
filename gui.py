"""Desktop frontend."""
import subprocess, sys, os, threading, queue
from pathlib import Path
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from build import build, tool_label, toolnames, environment

def open_folder(folder, title="Output folder"):
    try:
        if os.name=="nt":
            os.startfile(str(folder))
        else:
            subprocess.Popen(["open" if sys.platform=="darwin" else "xdg-open",str(folder)],env=environment())
    except OSError:
        messagebox.showinfo(title,str(folder))

def main():
    if sys.argv[1:2]==["--cli"]:
        return build(sys.argv[2:])
    root = tk.Tk()
    root.title("Episode I  |  Restoration Builder by CursedTolonos")
    bg, panel, mint, white, muted = "#0b1725","#15293e","#78e0d1","#f2f7ff","#b5c8db"
    root.configure(bg=bg)
    root.minsize(720,550)
    root.columnconfigure(0,weight=1)
    from tkinter.font import nametofont
    family=nametofont("TkDefaultFont").actual("family")
    def label(text,size,color=white,bold=False):
        w=tk.Label(root,text=text,font=(family,size,"bold" if bold else "normal"),fg=color,bg=bg,anchor="w")
        w.grid(sticky="ew",padx=30)
        return w
    header=tk.Frame(root,bg=bg)
    header.grid(sticky="ew",padx=30,pady=(22,4))
    tk.Label(header,text="PROJECT ZOHAR   /   EPISODE I     v1.1.0",font=(family,10,"bold"),fg=mint,bg=bg).pack(side="left")
    credit=tk.Label(header,text="Created by CursedTolonos",font=(family,10,"bold underline"),
                    fg=mint,bg=bg,cursor="hand2",takefocus=True,highlightcolor=mint,highlightbackground=bg,highlightthickness=1)
    credit.pack(side="right",padx=(14,0))
    for event in ("<Button-1>","<Return>","<space>"):
        credit.bind(event,lambda _: open_folder("https://github.com/CursedTolonos","GitHub profile"))
    label("Episode I visual restoration",21,white,True)
    label("Build a private mod from your two game copies. English voices and captions stay enabled.",10,muted)
    home=Path(os.environ.get("APPDATA","."))/"zohar/data/x1/main.zpk"
    app=Path(sys.executable).parent
    defaults=[str(app) if (app/toolnames[0]).exists() else "",str(home) if home.is_file() else "","",str(Path.home()/"Downloads"/"episode1-restoration.zpk")]
    fields=[];controls=[]
    def button(parent,title,cmd,primary=False):
        b=tk.Button(parent,text=title,command=cmd,fg=bg if primary else white,bg=mint if primary else "#23425d",activebackground="#a2ece3",activeforeground=bg,relief="flat",bd=0,padx=15,pady=6,cursor="hand2",font=(family,10,"bold"))
        if sys.platform=="darwin":
            b=ttk.Button(parent,text=title,command=cmd)
        controls.append(b)
        return b
    def browse(i):
        if i==0:
            s=filedialog.askdirectory(title=tool_label)
        elif i==3:
            s=filedialog.asksaveasfilename(title="Choose a new mod filename",initialfile="episode1-restoration.zpk",defaultextension=".zpk",filetypes=[("Mod pack","*.zpk")])
        else:
            s=filedialog.askopenfilename(title="Choose your game copy",filetypes=[("ISO or converted pack","*.iso *.ISO *.zpk *.ZPK")])
        if s: fields[i].set(s)
    for i,title in enumerate(["Project Zohar   ·   "+tool_label,"US game   ·   ISO or main.zpk","Japanese game   ·   original ISO or main.zpk","Save mod as   ·   choose a new file"]):
        label(title,10,white,True).grid_configure(pady=(10,3))
        row=tk.Frame(root,bg=panel)
        row.grid(sticky="ew",padx=30)
        var=tk.StringVar(value=defaults[i]);fields.append(var)
        e=tk.Entry(row,textvariable=var,relief="flat",bg=panel,fg=white,insertbackground=mint,disabledbackground=panel,disabledforeground=muted)
        e.pack(side="left",fill="x",expand=True,padx=10)
        controls.append(e)
        button(row,"Browse",lambda i=i:browse(i)).pack(side="right")
    options=tk.Frame(root,bg=bg)
    options.grid(sticky="w",padx=26,pady=(10,0))
    parts={}
    def toggle(parent,title):
        value=tk.BooleanVar(value=True)
        widget=tk.Checkbutton(parent,text=title,variable=value,fg=white,bg=bg,
                              selectcolor=panel,activeforeground=mint,activebackground=bg)
        controls.append(widget)
        return value,widget
    for name,title in (("albedo","Albedo models"),("cap","Matthews’s cap"),("movie","Song of Nephilim movie")):
        parts[name],widget=toggle(options,title)
        widget.pack(side="left",padx=(0,12))
    effects,cb=toggle(root,"Include experimental sound effects   ·   clear for untouched US audio")
    cb.grid(sticky="w",padx=26,pady=(0,0))
    titlemark,tb=toggle(root,"Restored mark on the title screen   ·   clear if another mod changes the title")
    tb.grid(sticky="w",padx=26,pady=(0,5))
    def sync_audio(*_):
        cb.config(state="normal" if parts["movie"].get() else "disabled")
    parts["movie"].trace_add("write",sync_audio)
    bar=ttk.Progressbar(root,mode="indeterminate")
    bar.grid(sticky="ew",padx=30,pady=7)
    status=label("Ready. Allow about 10 GB of free space per ISO.",10,muted)
    actions=tk.Frame(root,bg=bg);actions.grid(sticky="ew",padx=30,pady=(12,20))
    messages=queue.Queue();busy=False
    def work(args):
        try:
            result=build(args,lambda t,frame=None:messages.put(("progress",(t,frame))))
            messages.put(("done",result))
        except Exception as exc:messages.put(("error",str(exc)))
    def poll():
        nonlocal busy
        while not messages.empty():
            kind,msg=messages.get()
            if kind=="progress":
                text,frame=msg
                status.config(text=text)
                if frame is not None:
                    bar.stop()
                    bar.configure(mode="determinate",maximum=9772,value=frame)
                elif str(bar.cget("mode"))=="determinate":
                    bar.configure(mode="indeterminate",maximum=100,value=0)
                    bar.start(12)
                continue
            busy=False;bar.stop()
            bar.configure(mode="determinate",maximum=100,value=100 if kind=="done" else 0)
            for w in controls:w.config(state="normal")
            sync_audio()
            if kind=="done":
                status.config(text="Verified. Move older restoration packs out of mods/x1 before adding this one.",fg=mint)
                show.config(command=lambda p=msg:open_folder(p.parent))
                show.pack(side="left")
            else:
                status.config(text="Build stopped. Check your paths and source editions.",fg="#ffb996")
                messagebox.showerror("Could not build",msg)
        if busy:root.after(150,poll)
    def start():
        nonlocal busy
        if busy:return
        paths=[v.get().strip().strip('"') for v in fields]
        if not all(paths):
            messagebox.showwarning("Missing path","Choose all four paths first.");return
        args=[s for pair in zip(("--tools","--us","--jp","--output"),paths) for s in pair]
        if not any(value.get() for value in parts.values()):
            messagebox.showwarning("Nothing selected","Select at least one restoration option.");return
        args.extend("--skip-"+name for name,value in parts.items() if not value.get())
        if not effects.get():args.append("--original-audio")
        if not titlemark.get():args.append("--no-title-mark")
        busy=True;show.pack_forget()
        bar.configure(mode="indeterminate",maximum=100,value=0)
        bar.start(12);status.config(text="Checking your selections…",fg=muted)
        for w in controls:w.config(state="disabled")
        threading.Thread(target=work,args=(args,),daemon=True).start()
        root.after(100,poll)
    show=button(actions,"Open output folder",lambda:None)
    button(actions,"Build mod",start,True).pack(side="right")
    root.protocol("WM_DELETE_WINDOW",lambda:messagebox.showinfo("Building","Please wait for verification and cleanup.") if busy else root.destroy())
    if sys.argv[1:2]==["--smoke-test"]:
        root.update()
        root.destroy()
    else:
        root.mainloop()

if __name__=="__main__":main()
