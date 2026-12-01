// Write a constraint to generate the pattern 12345543211234554321..... 
// Create an array such that it stores the numbers in the pattern 12345 and once it reached 5 it starts storing in reverse order 5,4,3,2,1 and the loop goes on

// For n = 10 => 1,2,3,4,5,5,4,3,2,1
// For n = 14 => 1,2,3,4,5,5,4,3,2,1,1,2,3,4

class Packet;
    rand int arr[];

    constraint c_size{
        arr.size() inside {[5:60]};
    }
    
    constraint c_pattern{
        foreach(arr[i]){
            if((i%10) < 5){
                arr[i] == (i%10) + 1;
            }
            else {
                arr[i] == (10 - (i%10));
            }
        }
    }
endclass: Packet

module test;
    Packet p;

    initial begin
        p = new();
        repeat(5) begin
            if(p.randomize()) begin
                $display("%0d", p.arr.size());
                $display("%p",p.arr);
            end
        end
    end
endmodule