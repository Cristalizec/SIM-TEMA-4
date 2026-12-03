import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import csv
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
from engine import MODULES, defaults, solve

BG='#102923'; PANEL='#173d34'; FG='#e3f5ee'; ACC='#52d3a1'
class App(tk.Tk):
    def __init__(self):
        super().__init__(); self.title('PySimulation | Unidad 4'); self.geometry('1250x820'); self.minsize(900,650); self.configure(bg=BG)
        self.style=ttk.Style(self); self.style.theme_use('clam'); self.style.configure('Treeview',background='#f2f8f5',foreground='#16372d',rowheight=28,fieldbackground='#f2f8f5'); self.style.configure('Treeview.Heading',background='#d8eee5',foreground='#16372d'); self.style.configure('TNotebook',background=BG,borderwidth=0); self.style.configure('TNotebook.Tab',padding=(16,8));
        side=tk.Frame(self,bg=PANEL,width=240); side.pack(side='left',fill='y'); side.pack_propagate(False)
        tk.Label(side,text='PySimulation',font=('Segoe UI',21,'bold'),bg=PANEL,fg=FG).pack(anchor='w',padx=18,pady=(25,4)); tk.Label(side,text='LABORATORIO DE EXPERIMENTACIÓN',font=('Segoe UI',8),bg=PANEL,fg=ACC).pack(anchor='w',padx=18,pady=(0,22)); self.nav=[]
        for i,(name,_,_) in enumerate(MODULES):
            b=tk.Button(side,text=name,anchor='w',command=lambda i=i:self.select(i),bg=PANEL,fg=FG,activebackground='#28735a',activeforeground=FG,relief='flat',padx=13,pady=12,font=('Segoe UI',10)); b.pack(fill='x',padx=8,pady=2); self.nav.append(b)
        tk.Label(side,text='20 métodos · 6 módulos\nSimulación y validación',justify='left',bg=PANEL,fg='#a4c9bc',font=('Segoe UI',10)).pack(side='bottom',anchor='w',padx=18,pady=24)
        main=tk.Frame(self,bg=BG); main.pack(side='left',fill='both',expand=True,padx=22,pady=18)
        self.heading=tk.Label(main,bg=BG,fg=FG,font=('Segoe UI',22,'bold'),anchor='w'); self.heading.pack(fill='x'); self.sub=tk.Label(main,bg=BG,fg=ACC,anchor='w',font=('Segoe UI',10)); self.sub.pack(fill='x',pady=(0,12))
        self.form=tk.Frame(main,bg=PANEL,padx=14,pady=10); self.form.pack(fill='x'); self.form.columnconfigure(1,weight=1); self.form.columnconfigure(3,weight=1)
        actions=tk.Frame(main,bg=BG); actions.pack(fill='x',pady=10)
        for label,cmd,col in [('Ejecutar / simular',self.run,ACC),('Restablecer ejemplo',lambda:self.select(self.i),'#d8eee5'),('Exportar CSV',self.export,'#d8eee5')]: tk.Button(actions,text=label,command=cmd,bg=col,fg='#102923',relief='flat',padx=14,pady=7,font=('Segoe UI',10,'bold')).pack(side='left',padx=(0,8))
        self.status=tk.Label(actions,text='',bg=BG,fg=FG); self.status.pack(side='right')
        tabs=ttk.Notebook(main); tabs.pack(fill='both',expand=True); result=tk.Frame(tabs,bg='#f2f8f5'); graph=tk.Frame(tabs,bg='#f2f8f5'); tabs.add(result,text='Resultados y procedimiento'); tabs.add(graph,text='Gráfica')
        cols=('metodo','formula','valor','unidad'); self.tree=ttk.Treeview(result,columns=cols,show='headings',height=8); widths=(190,250,110,90)
        for c,w,t in zip(cols,widths,('Método','Fórmula','Resultado','Unidad')): self.tree.heading(c,text=t); self.tree.column(c,width=w,anchor='e' if c=='valor' else 'w')
        self.tree.pack(fill='x',padx=10,pady=10); self.note=tk.Text(result,wrap='word',height=9,font=('Segoe UI',11),bg='#f2f8f5',fg='#16372d',relief='flat',padx=12,pady=5); self.note.pack(fill='both',expand=True); self.note.config(state='disabled')
        self.fig=Figure(figsize=(7,4),dpi=100,facecolor='#f2f8f5'); self.canvas=FigureCanvasTkAgg(self.fig,master=graph); self.canvas.get_tk_widget().pack(fill='both',expand=True); self.select(0)
    def select(self,i):
        self.i=i; self.heading.config(text=MODULES[i][0]); self.sub.config(text='Subtema '+MODULES[i][1]+'  /  Modifica los datos y ejecuta el modelo')
        for j,b in enumerate(self.nav): b.config(bg='#28735a' if i==j else PANEL)
        for w in self.form.winfo_children(): w.destroy()
        self.entries={}
        for j,(k,label,val) in enumerate(MODULES[i][2]):
            row,col=divmod(j,2); tk.Label(self.form,text=label,bg=PANEL,fg=FG,anchor='w',font=('Segoe UI',9)).grid(row=row,column=col*2,sticky='w',padx=(0,6),pady=4); e=ttk.Entry(self.form,width=21); e.insert(0,val); e.grid(row=row,column=col*2+1,sticky='ew',padx=(0,12),pady=4); self.entries[k]=e
        self.run()
    def run(self):
        try: self.rows,self.notes,c=solve(self.i,{k:e.get() for k,e in self.entries.items()})
        except Exception as e:
            self.rows=[]; self.tree.delete(*self.tree.get_children()); self.note.config(state='normal'); self.note.delete('1.0','end'); self.note.config(state='disabled'); self.fig.clear(); self.canvas.draw(); self.status.config(text='Entrada inválida'); messagebox.showerror('Revisar datos',str(e)); return
        self.tree.delete(*self.tree.get_children())
        for k,f,v,u in self.rows: self.tree.insert('', 'end',values=(k,f,f'{v:.8g}',u))
        self.note.config(state='normal'); self.note.delete('1.0','end'); self.note.insert('1.0',self.notes); self.note.config(state='disabled'); self.status.config(text='Cálculo completado')
        self.fig.clear(); ax=self.fig.add_subplot(111); kind=c['kind']; color='#258362'
        if kind=='hist': ax.hist(c['x'],bins='auto',color=color,edgecolor='white'); ax.set_ylabel('Frecuencia')
        elif kind=='line': ax.plot(c['x'],c['y'],color=color,label='Simulado'); ax.axhline(c['ref'],color='#bd7635',ls='--',label='Referencia'); ax.legend()
        elif kind=='scatter': ax.scatter(c['x'],c['y'],color=color); ix=np.argsort(c['x']); ax.plot(c['x'][ix],c['fit'][ix],color='#bd7635')
        elif kind=='cdf': ax.step(np.r_[c['a'],c['x'],c['b']],np.r_[0,c['y'],1],where='post',color=color,label='Empírica'); ax.plot([c['a'],c['b']],[0,1],ls='--',color='#bd7635',label='Teórica'); ax.legend()
        ax.set_title(c['title']); ax.set_xlabel(c['xlabel']);
        if 'ylabel' in c: ax.set_ylabel(c['ylabel'])
        ax.grid(alpha=.2); self.fig.tight_layout(); self.canvas.draw()
    def export(self):
        if not self.rows: return
        path=filedialog.asksaveasfilename(defaultextension='.csv',filetypes=[('CSV','*.csv')]);
        if not path: return
        with open(path,'w',newline='',encoding='utf-8-sig') as f:
            w=csv.writer(f); w.writerow(['Método','Fórmula','Resultado','Unidad']); w.writerows(self.rows); w.writerow([]); w.writerow(['Interpretación',self.notes])
        self.status.config(text='CSV exportado')
if __name__=='__main__': App().mainloop()
