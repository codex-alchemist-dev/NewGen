import re,subprocess,sys,json
SRC="/opt/arch/mcpat/ProcessorDescriptionFiles/ARM_A9_2GHz.xml"
def setp(t,name,val,count=0):
    return re.sub(rf'(name="{name}" value=")[^"]*(")', rf'\g<1>{val}\g<2>', t, count=count)
def run(tag, clk, width, rob, iw, irf, frf, alu, fpu, mul, threads, lq, sq, il1kb, dl1kb, tech=22):
    t=open(SRC).read()
    t=setp(t,"number_of_cores",1); t=setp(t,"core_tech_node",tech); t=setp(t,"target_core_clockrate",clk)
    for p in ["fetch_width","decode_width","issue_width","commit_width","peak_issue_width"]: t=setp(t,p,width)
    t=setp(t,"ROB_size",rob); t=setp(t,"instruction_window_size",iw); t=setp(t,"fp_instruction_window_size",iw)
    t=setp(t,"phy_Regs_IRF_size",irf); t=setp(t,"phy_Regs_FRF_size",frf)
    t=setp(t,"ALU_per_core",alu); t=setp(t,"FPU_per_core",fpu); t=setp(t,"MUL_per_core",mul)
    t=setp(t,"number_hardware_threads",threads); import os; t=setp(t,"device_type",os.environ.get("DEV","0"))
    t=setp(t,"load_buffer_size",lq); t=setp(t,"store_buffer_size",sq)
    # L1 sizes: icache_config / dcache_config first field is capacity bytes
    t=re.sub(r'(name="icache_config" value=")(\d+)', lambda m:m[1]+str(il1kb*1024), t)
    t=re.sub(r'(name="dcache_config" value=")(\d+)', lambda m:m[1]+str(dl1kb*1024), t)
    fn=f"{tag}.xml"; open(fn,"w").write(t)
    out=subprocess.run(["/opt/arch/mcpat/mcpat","-infile",fn,"-print_level","2","-opt_for_clk","0"],capture_output=True,text=True,timeout=900).stdout
    open(f"{tag}.out","w").write(out)
    blk=out.split("Core:")[1].split("\n\n")[0]
    g=lambda k: float(re.search(k+r"\s*=\s*([\d.e+-]+)",blk)[1])
    r=dict(tag=tag,area=g("Area"),peak=g("Peak Dynamic"),sub=g("Subthreshold Leakage"),gate=g("Gate Leakage"),rt=g("Runtime Dynamic"))
    print(json.dumps(r)); return r
if __name__=="__main__":
    a=sys.argv[1:]; run(a[0],*[int(x) for x in a[1:]])
