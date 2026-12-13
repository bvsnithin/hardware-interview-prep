// Write a constraint to generate the pattern 9 19 29 39 49 59 69 79. 

class Packet;
    rand int arr[];

    constraint c_arr_size{
        arr.size() inside {[5:20]};
    }

    constraint c_arr{
        foreach(arr[i]){
            arr[i] == 9 + 10*i;
        }
    }
endclass: Packet

module test;
    Packet p;

    initial begin
        p = new();
        repeat(10) begin
            if(p.randomize()) begin
                $display("%0d", p.arr.size());
                $display("%p", p.arr);
            end
            else begin
                $display("Randomization has failed! :')");
            end
            $display("---------------------");
       end
    end
endmodule