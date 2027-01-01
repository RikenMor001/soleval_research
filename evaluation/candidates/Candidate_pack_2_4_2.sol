
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract Candidate_pack_2_4_2 {

    function pack_2_4(bytes2 left, bytes4 right) internal pure returns (bytes6 result) {
    return bytes6(uint48(bytes6(left)) << 32 | uint48(bytes4(right)));
}

    
    function pack(
        bytes2 left,
        bytes4 right
    ) external pure returns (bytes6) {
        return pack_2_4(left, right);
    }


}
